"""
URL configuration for intmon project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
import object.views as views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path("project-<p_id>/",views.project, name='project'),
    path('system-<sys_id>/', views.system, name='system'),
    path('systems/', views.list_system, name='systems'),
    path('alarms/', views.list_alarms, name='alarms'),
    path('projects/', views.list_project, name='projects'),
    path('update/', views.update, name='update'),
    path('populate-<sys_id>', views.populate_from_ext)
]
