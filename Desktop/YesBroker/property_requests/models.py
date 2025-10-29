from django.db import models
from django.contrib.auth.models import User
from properties.models import Property

class PropertyRequest(models.Model):
    sender = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='sent_requests',
        help_text='User who sent the request for property inquiry.'
    )
    property = models.ForeignKey(
        Property, on_delete=models.CASCADE, related_name='requests',
        help_text='Property for which the request is made.'
    )
    message = models.TextField(blank=True, help_text='Optional message from the user.')
    approved = models.BooleanField(default=False, help_text='Whether the request is approved.')
    paid = models.BooleanField(default=False, help_text='Whether the payment is completed for this request.')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request by {self.sender.username} for {self.property.title}"

    def mark_paid_and_approved(self):
        self.paid = True
        self.approved = True
        self.save()
