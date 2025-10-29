from django import forms
from .models import Property, PropertyPhoto
from django.forms import modelformset_factory

class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ['title', 'property_type', 'address', 'price', 'description']


# Updated Photo FormSet with can_delete support and optional photo field
PropertyPhotoFormSet = modelformset_factory(
    PropertyPhoto,
    fields=('photo',),
    extra=5,  # Allow upload of up to 5 additional photos
    max_num=5,
    validate_max=True,
    can_delete=True,  # Enables delete checkboxes for editing
)

# Make the photo field optional for editing (so users don't have to re-upload)
for field in PropertyPhotoFormSet.form.base_fields.values():
    field.required = False
