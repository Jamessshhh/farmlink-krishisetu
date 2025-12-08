from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Equipment, Booking, CropListing, CropOrder
from .forms import EquipmentForm, CropForm
from .utils import get_seasonal_insight

# ==========================================
# 1. HOME & DASHBOARD
# ==========================================

def home(request):
    insight = get_seasonal_insight()
    return render(request, 'marketplace/home.html', {'insight': insight})

@login_required(login_url='/login/')
def dashboard(request):
    equipment_count = Equipment.objects.filter(owner=request.user).count()
    crop_count = CropListing.objects.filter(seller=request.user).count()
    
    user_location = "Unknown"
    if hasattr(request.user, 'profile'):
        user_location = request.user.profile.district
        
    context = {
        'equipment_count': equipment_count,
        'crop_count': crop_count,
        'location': user_location
    }
    return render(request, 'marketplace/dashboard.html', context)


# ==========================================
# 2. EQUIPMENT RENTAL SYSTEM
# ==========================================

def equipment_list(request):
    equipments = Equipment.objects.filter(is_available=True)
    return render(request, 'marketplace/equipment_list.html', {'equipments': equipments})

@login_required(login_url='/login/')
def equipment_detail(request, id):
    equipment = get_object_or_404(Equipment, id=id)

    if request.method == 'POST':
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        
        Booking.objects.create(
            equipment=equipment,
            renter=request.user,
            start_date=start_date,
            end_date=end_date,
            status='PENDING'
        )
        messages.success(request, 'Rental request sent! Check "Notifications" for updates.')
        return redirect('booking_manager')

    return render(request, 'marketplace/equipment_detail.html', {'equipment': equipment})

@login_required(login_url='/login/')
def add_equipment(request):
    if request.method == 'POST':
        form = EquipmentForm(request.POST, request.FILES)
        if form.is_valid():
            equipment = form.save(commit=False)
            equipment.owner = request.user
            equipment.save()
            messages.success(request, 'Success! Equipment listed.')
            return redirect('my_listings')
    else:
        user_location = ""
        try:
            if hasattr(request.user, 'profile'):
                user_location = request.user.profile.district
        except: pass
        form = EquipmentForm(initial={'location': user_location})
    return render(request, 'marketplace/add_equipment.html', {'form': form})

@login_required(login_url='/login/')
def my_listings(request):
    my_equipment = Equipment.objects.filter(owner=request.user)
    return render(request, 'marketplace/my_listings.html', {'equipments': my_equipment})


# ==========================================
# 3. CROP MARKETPLACE SYSTEM
# ==========================================

def crop_list(request):
    crops = CropListing.objects.filter(is_sold=False)
    return render(request, 'marketplace/crop_list.html', {'crops': crops})

@login_required(login_url='/login/')
def crop_detail(request, id):
    crop = get_object_or_404(CropListing, id=id)
    
    if request.method == 'POST':
        qty = int(request.POST.get('quantity', 1))
        CropOrder.objects.create(
            crop=crop,
            buyer=request.user,
            quantity_kg=qty,
            status='PENDING'
        )
        messages.success(request, 'Order placed! Wait for seller approval.')
        return redirect('booking_manager')

    return render(request, 'marketplace/crop_detail.html', {'crop': crop})

@login_required(login_url='/login/')
def sell_crop(request):
    if request.method == 'POST':
        form = CropForm(request.POST, request.FILES)
        if form.is_valid():
            crop = form.save(commit=False)
            crop.seller = request.user
            crop.save()
            messages.success(request, 'Crop listed for sale.')
            return redirect('my_shop')
    else:
        user_location = ""
        try:
            if hasattr(request.user, 'profile'):
                user_location = request.user.profile.district
        except: pass
        form = CropForm(initial={'location': user_location})
    return render(request, 'marketplace/sell_crop.html', {'form': form})

@login_required(login_url='/login/')
def my_shop(request):
    my_crops = CropListing.objects.filter(seller=request.user)
    return render(request, 'marketplace/my_shop.html', {'crops': my_crops})


# ==========================================
# 4. NOTIFICATION & BOOKING MANAGER
# ==========================================

@login_required(login_url='/login/')
def booking_manager(request):
    my_equipment = Equipment.objects.filter(owner=request.user)
    incoming_eq = Booking.objects.filter(equipment__in=my_equipment).order_by('-created_at')
    outgoing_eq = Booking.objects.filter(renter=request.user).order_by('-created_at')

    my_crops = CropListing.objects.filter(seller=request.user)
    incoming_crop = CropOrder.objects.filter(crop__in=my_crops).order_by('-created_at')
    outgoing_crop = CropOrder.objects.filter(buyer=request.user).order_by('-created_at')

    context = {
        'incoming_eq': incoming_eq,
        'outgoing_eq': outgoing_eq,
        'incoming_crop': incoming_crop,
        'outgoing_crop': outgoing_crop
    }
    return render(request, 'marketplace/booking_manager.html', context)

# --- APPROVAL ACTIONS ---

@login_required(login_url='/login/')
def approve_booking(request, id):
    booking = get_object_or_404(Booking, id=id)
    if request.user == booking.equipment.owner:
        booking.status = 'CONFIRMED'
        booking.save()
        messages.success(request, 'Booking confirmed!')
    return redirect('booking_manager')

@login_required(login_url='/login/')
def reject_booking(request, id):
    booking = get_object_or_404(Booking, id=id)
    if request.user == booking.equipment.owner:
        booking.status = 'REJECTED'
        booking.save()
        messages.warning(request, 'Booking rejected.')
    return redirect('booking_manager')

@login_required(login_url='/login/')
def approve_crop_order(request, id):
    order = get_object_or_404(CropOrder, id=id)
    if request.user == order.crop.seller:
        order.status = 'CONFIRMED'
        order.save()
        messages.success(request, 'Order accepted!')
    return redirect('booking_manager')

@login_required(login_url='/login/')
def reject_crop_order(request, id):
    order = get_object_or_404(CropOrder, id=id)
    if request.user == order.crop.seller:
        order.status = 'REJECTED'
        order.save()
        messages.warning(request, 'Order rejected.')
    return redirect('booking_manager')


# ==========================================
# 5. EDIT & DELETE ACTIONS (NEW)
# ==========================================

# --- EQUIPMENT ---
@login_required(login_url='/login/')
def edit_equipment(request, id):
    equipment = get_object_or_404(Equipment, id=id)
    if request.user != equipment.owner:
        messages.error(request, "Not authorized.")
        return redirect('my_listings')

    if request.method == 'POST':
        form = EquipmentForm(request.POST, request.FILES, instance=equipment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Equipment updated!')
            return redirect('my_listings')
    else:
        form = EquipmentForm(instance=equipment)
    return render(request, 'marketplace/add_equipment.html', {'form': form})

@login_required(login_url='/login/')
def delete_equipment(request, id):
    equipment = get_object_or_404(Equipment, id=id)
    if request.user == equipment.owner:
        equipment.delete()
        messages.success(request, 'Equipment removed.')
    return redirect('my_listings')

# --- CROPS ---
@login_required(login_url='/login/')
def edit_crop(request, id):
    crop = get_object_or_404(CropListing, id=id)
    if request.user != crop.seller:
        messages.error(request, "Not authorized.")
        return redirect('my_shop')

    if request.method == 'POST':
        form = CropForm(request.POST, request.FILES, instance=crop)
        if form.is_valid():
            form.save()
            messages.success(request, 'Crop updated!')
            return redirect('my_shop')
    else:
        form = CropForm(instance=crop)
    return render(request, 'marketplace/sell_crop.html', {'form': form})

@login_required(login_url='/login/')
def delete_crop(request, id):
    crop = get_object_or_404(CropListing, id=id)
    if request.user == crop.seller:
        crop.delete()
        messages.success(request, 'Crop removed.')
    return redirect('my_shop')