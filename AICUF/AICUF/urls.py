"""
URL configuration for AICUF project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import include, path
from django.views.generic import RedirectView  # Add this import
from django.conf import settings
from django.conf.urls.static import static
from level0 import views as level0_views #importing dashboard view directly

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', level0_views.dashboard, name='dashboard'), #setting dashboard as default
    path('level0/', include('level0.urls')), #including level0 app urls
    path('student/', include('student.urls')), # including student app urls
    path('council/', include('council.urls')), #including council app urls
    path('coordinator/', include('coordinator.urls')), #including coordinator app urls
    path("custom-admin/", include("admin_panel.admin_urls")), #including admin app urls
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)