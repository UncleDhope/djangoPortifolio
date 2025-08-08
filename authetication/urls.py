import django.contrib.auth.views
from django.contrib import messages
from django.urls import path
from django.contrib.auth.views import PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, \
    PasswordResetCompleteView
from . import views
import django #logout


class CustomPasswordResetView(PasswordResetView):
    def form_valid(self, form):
        email = form.cleaned_data['email']
        from django.contrib.auth import get_user_model
        User = get_user_model()
        if not User.objects.filter(email=email).exists():
            messages.error(self.request, "No account found with this email.")
            return self.form_invalid(form)
        self.request.session['reset_email'] = email
        response = super().form_valid(form)
        messages.success(self.request, "Password reset link sent to your email.")
        return response

    def form_invalid(self, form):
        messages.error(self.request, "Please enter a valid email address.")
        return super().form_invalid(form)


class CustomPasswordResetDoneView(PasswordResetDoneView):


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['email'] = self.request.session.get('reset_email', '')
        return context


class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['uidb64'] = self.kwargs.get('uidb64', '')
        context['token'] = self.kwargs.get('token', '')
        return context
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Your password has been reset successfully.")
        return response


class CustomPasswordResetCompleteView(PasswordResetCompleteView):
    pass


urlpatterns = [
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', django.contrib.auth.views.LogoutView.as_view(), name='logout'),
    path('password_reset/', CustomPasswordResetView.as_view(template_name='templates/password_reset.html'),
         name='password_reset'),
    path('password_reset/done/',
         CustomPasswordResetDoneView.as_view(template_name='templates/password_reset_done.html'),
         name='password_reset_done'),
    path('reset/<uidb64>/<token>/',
         PasswordResetConfirmView.as_view(template_name='templates/password_reset_confirm.html'),
         name='password_reset_confirm'),
    path('reset/done/', PasswordResetCompleteView.as_view(template_name='templates/password_reset_complete.html'),
         name='password_reset_complete'),

    # dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    path('All Project/', views.all_projects, name='All projects'),
    path('Add Projects/', views.add_projects, name='Add projects'),
    path('Categories/', views.project_categories, name='Project categories'),
    path('Featured Projects/', views.featured_project, name='featured projects'),
    path('all messages/', views.all_messages, name='all messages'),
    path('all testimonials/', views.all_testimonial, name='all testimonials'),
    path('profile/', views.edit_profile, name='edit profile')
]
