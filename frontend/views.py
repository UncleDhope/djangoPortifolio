from django.shortcuts import render

# Create your views here.

# index view
def index(request):
    return render(request, 'templates/index.html')

# portfolio details view
def portfolio_details(request):
    return render(request, 'templates/portifolio-details.html')

# service-details view
def service_details(request):
    return render(request, 'templates/service-details.html')


# login view
def login(request):
    return render(request, 'templates/login.html')