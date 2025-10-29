from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages
from django.core.paginator import Paginator
from django.core.mail import send_mail
from .models import Property, PropertyPhoto, PropertyViewPayment
from .forms import PropertyForm, PropertyPhotoFormSet

# -----------------------------
# Property List View
# -----------------------------
@login_required
def property_list(request):
    properties_list = Property.objects.all().order_by('-id')
    paginator = Paginator(properties_list, 6)
    page_number = request.GET.get('page')
    properties = paginator.get_page(page_number)

    approved_requests = {
        prop.id: prop.requests.filter(sender=request.user, approved=True).exists()
        for prop in properties
    }

    return render(request, 'properties/property_list.html', {
        'properties': properties,
        'approved_requests': approved_requests,
        'paginator': paginator,
    })

# -----------------------------
# Create a Property
# -----------------------------
@login_required
def property_create(request):
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        formset = PropertyPhotoFormSet(request.POST, request.FILES, queryset=PropertyPhoto.objects.none())

        if form.is_valid() and formset.is_valid():
            property_obj = form.save(commit=False)
            property_obj.owner = request.user
            property_obj.save()

            for photo_form in formset.cleaned_data:
                if photo_form and photo_form.get('photo'):
                    PropertyPhoto.objects.create(property=property_obj, photo=photo_form['photo'])

            messages.success(request, "Property created successfully!")
            return redirect('properties-home')

        messages.error(request, "There was an error with the form. Please fix the highlighted fields.")
        print("Form Errors:", form.errors)
        print("Formset Errors:", formset.errors)

    else:
        form = PropertyForm()
        formset = PropertyPhotoFormSet(queryset=PropertyPhoto.objects.none())

    return render(request, 'properties/property_form.html', {'form': form, 'formset': formset})

# -----------------------------
# Property Detail View
# -----------------------------
@login_required
def property_detail(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)

    # Owner always has access
    if property_obj.owner == request.user:
        user_has_paid = True
    else:
        user_has_paid = property_obj.view_payments.filter(user=request.user).exists() if request.user.is_authenticated else False

    return render(request, 'properties/property_detail.html', {
        'property': property_obj,
        'user_has_paid': user_has_paid,
    })

# -----------------------------
# Manual UPI Payment Submission View
# -----------------------------
@login_required
def property_payment(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)
    error = success = None

    # Redirect if already paid or owner
    if PropertyViewPayment.objects.filter(property=property_obj, user=request.user).exists() or property_obj.owner == request.user:
        return redirect('property-detail', property_id=property_id)

    if request.method == "POST":
        utr = request.POST.get("utr")
        if not utr:
            error = "Please enter your UPI Transaction ID (UTR)."
        else:
            # Send notification email to admin
            send_mail(
                subject="UPI Payment Verification Needed",
                message=f"User {request.user.username} requests access to property {property_obj.title} (ID: {property_obj.id}).\nUTR: {utr}",
                from_email="no-reply@yourdomain.com",
                recipient_list=["your.admin@email.com"],
            )
            success = "Payment proof submitted! Admin will verify and unlock your access soon."

    return render(request, "properties/property_payment.html", {
        "property": property_obj,
        "error": error,
        "success": success,
    })

# -----------------------------
# Edit a Property
# -----------------------------
@login_required
def property_edit(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)
    if property_obj.owner != request.user:
        return HttpResponseForbidden("You are not allowed to edit this property.")

    form = PropertyForm(instance=property_obj)
    formset = PropertyPhotoFormSet(queryset=PropertyPhoto.objects.filter(property=property_obj))

    if request.method == "POST":
        form = PropertyForm(request.POST, instance=property_obj)
        formset = PropertyPhotoFormSet(request.POST, request.FILES, queryset=PropertyPhoto.objects.filter(property=property_obj))

        if form.is_valid() and formset.is_valid():
            form.save()

            for photo_form in formset.cleaned_data:
                if photo_form and photo_form.get('photo') and not photo_form.get('DELETE', False):
                    PropertyPhoto.objects.create(property=property_obj, photo=photo_form['photo'])
                elif photo_form.get('DELETE', False) and photo_form.get('id'):
                    photo_form['id'].delete()

            messages.success(request, "Property updated successfully!")
            return redirect('properties-home')

        messages.error(request, "Form submission failed. Please correct the errors.")
        print("Form Errors:", form.errors)
        print("Formset Errors:", formset.errors)

    return render(request, 'properties/property_form.html', {
        'form': form,
        'formset': formset,
        'edit': True,
    })

# -----------------------------
# Delete a Property
# -----------------------------
@login_required
def property_delete(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)
    if property_obj.owner != request.user:
        return HttpResponseForbidden("You are not allowed to delete this property.")

    if request.method == "POST":
        property_obj.delete()
        messages.success(request, "Property deleted successfully!")
        return redirect('properties-home')

    return render(request, 'properties/property_confirm_delete.html', {'property': property_obj})
