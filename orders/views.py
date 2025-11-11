from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required, permission_required # New import
from .models import Order, OrderItem
from menu.models import MenuItem
from customers.models import Customer # New import
from django.db.models import Q, F # Added Q import, F for expressions
from django.db.models import Sum, Count, DecimalField # New imports for aggregation, DecimalField for output_field
from datetime import datetime, timezone # New imports for date handling

@login_required
@permission_required('order.view_order', raise_exception=True)
def order_list(request):
    if request.method == 'POST':
        customer_id = request.POST.get('customer')
        customer = None
        if customer_id:
            customer = get_object_or_404(Customer, pk=customer_id)
        order = Order.objects.create(customer=customer) # Assign customer to order
        for key, value in request.POST.items():
            if key.startswith('quantity_') and int(value) > 0:
                item_id = key.replace('quantity_', '')
                menu_item = get_object_or_404(MenuItem, pk=item_id)
                quantity = int(value)
                OrderItem.objects.create(order=order, menu_item=menu_item, quantity=quantity)
        return redirect('orders:order_list')
    else:
        # Filtering and Sorting for Orders
        orders = Order.objects.all()

        status_filter = request.GET.get('status')
        if status_filter == 'completed':
            orders = orders.filter(is_completed=True)
        elif status_filter == 'pending':
            orders = orders.filter(is_completed=False)

        customer_filter_id = request.GET.get('customer_filter')
        if customer_filter_id:
            orders = orders.filter(customer__id=customer_filter_id)

        start_date_str = request.GET.get('start_date')
        end_date_str = request.GET.get('end_date')

        if start_date_str:
            start_date = datetime.strptime(start_date_str, '%Y-%m-%d').replace(tzinfo=timezone.utc)
            orders = orders.filter(created_at__gte=start_date)
        if end_date_str:
            end_date = datetime.strptime(end_date_str, '%Y-%m-%d').replace(tzinfo=timezone.utc)
            orders = orders.filter(created_at__lte=end_date)

        sort_by = request.GET.get('sort_by', '-created_at') # Default sort by newest
        orders = orders.order_by(sort_by)

        customers = Customer.objects.all().order_by('name') # Get all customers for filter dropdown

        # Search for Menu Items (for new order creation)
        query = request.GET.get('q')
        if query:
            menu_items = MenuItem.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query)
            )
        else:
            menu_items = MenuItem.objects.all()

        return render(request, 'orders/order_list.html', {
            'orders': orders,
            'menu_items': menu_items,
            'query': query,
            'customers': customers, # Pass all customers for new order creation dropdown
            'status_filter': status_filter, # Pass current filter to template
            'sort_by': sort_by, # Pass current sort to template
            'customer_filter_id': customer_filter_id, # Pass current customer filter to template
            'start_date': start_date_str, # Pass current start date to template
            'end_date': end_date_str # Pass current end date to template
        })

@login_required
@permission_required('order.view_order', raise_exception=True)
def order_detail(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, 'orders/order_detail.html', {'order': order})

@login_required
@permission_required('order.change_order', raise_exception=True)
@require_POST
def order_complete(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    order.is_completed = True
    order.save()
    return redirect('orders:order_list')

@login_required
@permission_required('order.change_orderitem', raise_exception=True)
@require_POST
def order_item_update(request, order_id, item_id):
    order_item = get_object_or_404(OrderItem, pk=item_id, order__pk=order_id)
    quantity = int(request.POST.get('quantity', 0))
    if quantity > 0:
        order_item.quantity = quantity
        order_item.save()
    else:
        order_item.delete() # If quantity is 0 or less, delete the item
    return redirect('orders:order_detail', order_id=order_id)

@login_required
@permission_required('order.delete_orderitem', raise_exception=True)
@require_POST
def order_item_delete(request, order_id, item_id):
    order_item = get_object_or_404(OrderItem, pk=item_id, order__pk=order_id)
    order_item.delete()
    return redirect('orders:order_detail', order_id=order_id)

@login_required
@permission_required('order.view_order', raise_exception=True) # Assuming view_order is sufficient for reports
def reports_view(request):
    orders = Order.objects.all()

    start_date_str = request.GET.get('start_date')
    end_date_str = request.GET.get('end_date')

    if start_date_str:
        start_date = datetime.strptime(start_date_str, '%Y-%m-%d').replace(tzinfo=timezone.utc)
        orders = orders.filter(created_at__gte=start_date)
    if end_date_str:
        end_date = datetime.strptime(end_date_str, '%Y-%m-%d').replace(tzinfo=timezone.utc)
        orders = orders.filter(created_at__lte=end_date)

    total_orders = orders.count()
    total_revenue = orders.filter(is_completed=True).aggregate(total_sum=Sum(F('items__menu_item__price') * F('items__quantity'), output_field=DecimalField()))['total_sum'] or 0

    top_selling_items = OrderItem.objects.filter(order__in=orders).values('menu_item__name').annotate(total_quantity=Sum('quantity')).order_by('-total_quantity')[:5]

    context = {
        'total_orders': total_orders,
        'total_revenue': total_revenue,
        'top_selling_items': top_selling_items,
        'start_date': start_date_str,
        'end_date': end_date_str,
    }
    return render(request, 'orders/reports.html', context)
