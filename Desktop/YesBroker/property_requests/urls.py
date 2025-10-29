from django.urls import path
from . import views

urlpatterns = [
    # For users to send property inquiry requests
    path('send/<int:property_id>/', views.send_request, name='send-request'),

    # Property owner dashboard to view and manage requests
    path('owner/requests/', views.property_owner_requests, name='property-owner-requests'),

    # Property owner approval action for individual requests
    path('approve/<int:request_id>/', views.approve_request, name='approve-request'),

    # Page for users to submit manual payment info to unlock property details
    path('property/<int:property_id>/pay/', views.property_payment, name='property-payment'),
]
