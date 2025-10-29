from django.contrib import admin
from .models import PropertyRequest

@admin.register(PropertyRequest)
class PropertyRequestAdmin(admin.ModelAdmin):
    list_display = ('sender', 'property', 'approved', 'paid', 'created_at')
    list_filter = ('approved', 'paid', 'created_at')
    search_fields = ('sender__username', 'property__title', 'message')
    ordering = ('-created_at',)
    actions = ['approve_requests', 'mark_paid']

    def approve_requests(self, request, queryset):
        updated = queryset.update(approved=True)
        self.message_user(request, f"{updated} request(s) approved.")
    approve_requests.short_description = "Approve selected requests"

    def mark_paid(self, request, queryset):
        updated = queryset.update(paid=True)
        self.message_user(request, f"{updated} request(s) marked paid.")
    mark_paid.short_description = "Mark selected requests as paid"
