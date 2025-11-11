from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required, permission_required # New import
from .models import MenuItem
from .forms import MenuItemForm
from django.db.models import Q

@login_required
def dashboard_view(request):
    return render(request, 'menu/dashboard.html')

@login_required
@permission_required('menu.view_menuitem', raise_exception=True)
def menu_item_list(request):
    query = request.GET.get('q')
    if query:
        items = MenuItem.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
    else:
        items = MenuItem.objects.all()
    return render(request, 'menu/menu_item_list.html', {'items': items, 'query': query})

@login_required
@permission_required('menu.add_menuitem', raise_exception=True)
def menu_item_create(request):
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu:menu_item_list')
    else:
        form = MenuItemForm()
    return render(request, 'menu/menu_item_form.html', {'form': form})

@login_required
@permission_required('menu.change_menuitem', raise_exception=True)
@require_POST
def menu_item_update(request, item_id):
    item = get_object_or_404(MenuItem, pk=item_id)
    form = MenuItemForm(request.POST, instance=item)
    if form.is_valid():
        form.save()
    return redirect('menu:menu_item_list')

@login_required
@permission_required('menu.delete_menuitem', raise_exception=True)
@require_POST
def menu_item_delete(request, item_id):
    item = get_object_or_404(MenuItem, pk=item_id)
    item.delete()
    return redirect('menu:menu_item_list')
