from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import HttpResponse

from .forms import UserRegistrationForm, WarrantyUploadForm
from .models import Warranty


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def dashboard(request):
    today = timezone.now().date()
    warranties = Warranty.objects.filter(user=request.user).order_by('-uploaded_at')
    active = [w for w in warranties if w.expiry_date >= today]
    expired = [w for w in warranties if w.expiry_date < today]
    total_count = len(active) + len(expired)
    return render(request, 'dashboard.html', {
        'active': active,
        'expired': expired,
        'total_count': total_count,
    })


@login_required
def upload_warranty(request):
    if request.method == 'POST':
        form = WarrantyUploadForm(request.POST, request.FILES)
        if form.is_valid():
            warranty = form.save(commit=False)
            warranty.user = request.user
            warranty.save()
            return redirect('dashboard')
    else:
        form = WarrantyUploadForm()
    return render(request, 'upload.html', {'form': form})


@login_required
def edit_warranty(request, warranty_id):
    warranty = get_object_or_404(Warranty, id=warranty_id, user=request.user)
    if request.method == 'POST':
        form = WarrantyUploadForm(request.POST, request.FILES, instance=warranty)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = WarrantyUploadForm(instance=warranty)
    return render(request, 'edit_warranty.html', {'form': form, 'warranty': warranty})


@login_required
def delete_warranty(request, warranty_id):
    warranty = get_object_or_404(Warranty, id=warranty_id, user=request.user)
    if request.method == 'POST':
        warranty.delete()
        return redirect('dashboard')
    return render(request, 'delete_warranty.html', {'warranty': warranty})
