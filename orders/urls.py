from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('', views.order_list, name='order_list'),
    path('reports/', views.reports_view, name='reports'), # New reports URL
    path('<int:order_id>/', views.order_detail, name='order_detail'),
    path('<int:order_id>/complete/', views.order_complete, name='order_complete'),
    path('<int:order_id>/item/<int:item_id>/update/', views.order_item_update, name='order_item_update'),
    path('<int:order_id>/item/<int:item_id>/delete/', views.order_item_delete, name='order_item_delete'),
]
