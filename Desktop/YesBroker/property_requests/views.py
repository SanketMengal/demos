from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import PropertyRequest
from .forms import PropertyRequestForm
from properties.models import Property


@login_required
def send_request(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)
    if request.method == 'POST':
        form = PropertyRequestForm(request.POST)
        if form.is_valid():
            prop_request = form.save(commit=False)
            prop_request.sender = request.user
            prop_request.property = property_obj
            prop_request.save()
            # Debug print - remove in production or replace with logging
            print('PropertyRequest created:', prop_request)
            return redirect('properties-home')
        else:
            print("Form errors:", form.errors)
    else:
        form = PropertyRequestForm()
    return render(request, 'property_requests/send_request.html', {
        'form': form,
        'property': property_obj,
    })


@login_required
def approve_request(request, request_id):
    prop_request = get_object_or_404(PropertyRequest, id=request_id)
    property_obj = prop_request.property
    # Only property owner can approve requests
    if request.user == property_obj.owner:
        prop_request.approved = True
        prop_request.save()
        return redirect('property-detail', property_id=property_obj.id)
    return redirect('properties-home')


@login_required
def property_owner_requests(request):
    requests = PropertyRequest.objects.filter(property__owner=request.user).order_by('-created_at')
    return render(request, 'property_requests/owner_requests.html', {
        'requests': requests,
    })


@login_required
def property_payment(request, property_id):
    property_obj = get_object_or_404(Property, id=property_id)
    # TODO: Implement manual UPI payment submission (UTR capture, validation, storage)
    return render(request, 'property_requests/property_payment.html', {
        'property': property_obj,
    })
