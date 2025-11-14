from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('upload/', views.upload_warranty, name='upload'),
    path('register/', views.register, name='register'),
    path('edit/<int:warranty_id>/', views.edit_warranty, name='edit_warranty'),
    path('delete/<int:warranty_id>/', views.delete_warranty, name='delete_warranty'),
]
