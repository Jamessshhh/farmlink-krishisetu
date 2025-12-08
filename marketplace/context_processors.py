from .models import Booking, CropOrder, Equipment, CropListing

def notification_count(request):
    count = 0
    if request.user.is_authenticated:
        # 1. Count pending requests for my Equipment
        my_equipment = Equipment.objects.filter(owner=request.user)
        equip_reqs = Booking.objects.filter(equipment__in=my_equipment, status='PENDING').count()
        
        # 2. Count pending requests for my Crops
        my_crops = CropListing.objects.filter(seller=request.user)
        crop_reqs = CropOrder.objects.filter(crop__in=my_crops, status='PENDING').count()
        
        count = equip_reqs + crop_reqs
        
    return {'notification_count': count}