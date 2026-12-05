from django.urls import path
from . import views

urlpatterns = [
    path('manage/', views.admin_manage, name='admin_manage'),
    path('manage/<int:pk>/action/', views.admin_action, name='admin_action'),
    path('manage/bulk/', views.admin_bulk_action, name='admin_bulk_action'),
    path('manage/logout/', views.admin_logout, name='admin_logout'),
]