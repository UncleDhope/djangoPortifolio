"""
URL configuration for portifolio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('frontend.urls')),
    path('auth/', include('authetication.urls')),
    path('backend/', include('backend.urls'))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_URL)

# Security Notes:
#
# static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) is only used in development (DEBUG = True). In production, configure a web server (e.g., Nginx) to serve media files.
# Ensure MEDIA_URL and MEDIA_ROOT are set in settings.py (already included in the previous step).
