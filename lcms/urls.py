"""
URL configuration for lcms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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

from django.conf import settings
from django.urls import include, path


urlpatterns = [
    path('', include('core.urls')),
    path("select2/", include("django_select2.urls")),
]

if settings.DEBUG:
    from django.contrib import admin
    from debug_toolbar.toolbar import debug_toolbar_urls

    # ---------------------------------------------------------------------------
    # Admin branding
    # ---------------------------------------------------------------------------
    admin.site.site_header = 'Legal Case Management System'
    admin.site.site_title = 'LCMS'
    admin.site.index_title = 'Dashboard'

    urlpatterns += [
        path("admin/", admin.site.urls),
        *debug_toolbar_urls(),
    ]
