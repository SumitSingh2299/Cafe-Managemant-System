from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('', views.menu_item_list, name='menu_item_list'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('add/', views.menu_item_create, name='menu_item_create'),
    path('<int:item_id>/update/', views.menu_item_update, name='menu_item_update'),
    path('<int:item_id>/delete/', views.menu_item_delete, name='menu_item_delete'),
]
