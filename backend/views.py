from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Project, Category
from .forms import ProjectForm
from django_ratelimit.decorators import ratelimit


# Create your views here.
@login_required
@ratelimit(key='ip', rate='10/m', method='POST', block=True)
def project_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST, request.FILES)  # connecting form to the incoming data
        if form.is_valid():
           project = form.save(commit=False)
           project.created_by = request.user
           project.save()
           form.save_m2m() # save Many-to-many relationships
           messages.success(request, f"Project '{project.project_name}' created successfully")
           return redirect('')
        else:
            messages.error(request, "Please fill in the info..")
    else:
        form = ProjectForm()
    return render(request, 'dashboard/Add_projects.html', {'form': form})