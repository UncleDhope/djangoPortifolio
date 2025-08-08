from django.contrib import messages
from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
# importing date and time library
from datetime import datetime


# Create your views here.
class CustomLoginView(LoginView):
    template_name = 'templates/login.html'

    # def post(self, request, *args, **kwargs):
    #     response = super().post(request, *args, **kwargs)
    #     if self.request.user.is_authenticated:
    #         messages.success(self.request, f"Welcome back, {self.request.user.username}!")
    #     return response
    #

    # form invalid is responsible for valication and credential errors
    def form_invalid(self, form):
        messages.error(self.request, "Invalid email or password")
        return super().form_invalid(form)

    # form valid is responsible for login and remember me
    def form_valid(self, form):
        # handle the remember me functionality
        login(self.request, form.get_user())

        remember_me = self.request.POST.get('remember_me')
        if not remember_me:
            # setting the session to expire when the browser closes
            self.request.session.set_expiry(0)
        return super().form_valid(form)

    # CustomLoginView: Extends LoginView to handle "Remember Me" by setting session expiry to 0(browser close) if unchecked.


@login_required
def dashboard(request):
    # fetching user data
    user = request.user
    user_info = {
        'username': user.username,
        'email': user.email,
        'first_name': user.first_name,
        'last_name': user.last_name,
    }

    # Generate time-based greetings
    current_hour = datetime.now().hour
    if current_hour < 12:
        greeting = "Good Morning"
    elif 12 <= current_hour < 17:
        greeting = "Good Afternoon"
    else:
        greeting = "Good evening"

    messages.info(request, "Welcome")
    return render(request, 'dashboard/index.html', {
        'user': user,
        'user_info': user_info,
        'greeting': greeting,
    })

@login_required
def all_projects(request):
    return render(request, 'dashboard/All_projects.html')


@login_required
def add_projects(request):
    return render(request, 'dashboard/Add_projects.html')


@login_required
def project_categories(request):
    return render(request, 'dashboard/categories.html')


@login_required
def featured_project(request):
    return render(request, 'dashboard/featured_projects.html')


@login_required
def all_messages(request):
    return render(request, 'dashboard/all_messages.html')


@login_required
def all_testimonial(request):
    return render(render, 'dashboard/all_testimonial.html')


@login_required
def edit_profile(request):
    return render(render, 'dashboard/Edit_profile.html')