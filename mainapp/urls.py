"""
URL configuration for app1 project.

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
from django.urls import path
from app1.views import *
from app2.views import *
from app3.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home1'),
    path('about1/', about_view, name='about1'),
    path('contact1/', contact_view, name='contact1'),
    path('home2/', home_view2, name='home2'),
    path('about2/', about_view2, name='about2'),
    path('contact2/', contact_view2, name='contact2'),
    path('home3/', home_view3, name='home3'),
    path('about3/', about_view3, name='about3'),
    path('contact3/', contact_view3, name='contact3'),
]
