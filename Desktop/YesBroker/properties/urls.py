from django.urls import path
from . import views

urlpatterns = [
    path('', views.property_list, name='properties-home'),
    path('new/', views.property_create, name='property-create'),
    path('property/<int:property_id>/', views.property_detail, name='property-detail'),
    path('property/<int:property_id>/edit/', views.property_edit, name='property-edit'),
    path('property/<int:property_id>/delete/', views.property_delete, name='property-delete'),
    path('property/<int:property_id>/payment/', views.property_payment, name='property-payment'),  # Manual UPI payment page
]
