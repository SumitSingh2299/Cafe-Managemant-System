from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm # New import
from django.contrib import messages # New import
from django.shortcuts import render, redirect # Ensure render and redirect are imported
from .models import Profile # New import
from django.contrib.auth import authenticate, login, logout # New import

class CustomLoginView(LoginView):
    template_name = 'users/login.html'
    redirect_authenticated_user = False # Allow authenticated users to see the login page

    def get(self, request, *args, **kwargs):
        print("DEBUG: CustomLoginView.get() called")
        return super().get(request, *args, **kwargs)

    def form_valid(self, form):
        username = form.cleaned_data.get('username')
        password = form.cleaned_data.get('password')
        user = authenticate(self.request, username=username, password=password)
        if user is not None:
            if hasattr(user, 'profile') and user.profile.is_approved:
                login(self.request, user)
                return super().form_valid(form)
            else:
                messages.error(self.request, 'Your account is awaiting admin approval or has been denied.')
                return self.form_invalid(form)
        else:
            messages.error(self.request, 'Invalid username or password.')
            return self.form_invalid(form)

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('users:login') # Redirect to login page after logout

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, is_approved=False)
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! Your account is awaiting admin approval.')
            return redirect('users:login')
    else:
        form = UserCreationForm()
    return render(request, 'users/register.html', {'form': form})
