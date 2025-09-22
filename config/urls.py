"""
URL configuration for config project.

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
from core import views as core_views
from django.contrib.auth import views as auth_views
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', core_views.home, name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='auth/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', core_views.register, name='register'),
    path('profile/', core_views.profile, name='profile'),
    path('catalog/', core_views.catalog, name='catalog'),
    path('catalog/<int:category_id>/services/', core_views.service_list, name='service_list'),
    path('subscribe/<int:service_id>/', core_views.subscribe_service, name='subscribe_service'),
    path('service/<int:service_id>/groups/', views.group_list, name='group_list'),
    path('group/<int:group_id>/join/', views.join_group, name='join_group'),
    path('group/create/', views.create_group, name='create_group'),
    path('group/<int:group_id>/leave/', views.leave_group, name='leave_group'),
    path('group/<int:pk>/delete/', views.delete_group, name='delete_group'),
    path('search/', views.search_view, name='search'),
]

