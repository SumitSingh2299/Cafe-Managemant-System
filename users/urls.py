from django.urls import path
from . import views # Changed import

app_name = 'users'

urlpatterns = [
    path('login/', views.CustomLoginView.as_view(), name='login'), # Changed
    path('logout/', views.CustomLogoutView.as_view(), name='logout'), # Changed
    path('register/', views.register_view, name='register'),
]
