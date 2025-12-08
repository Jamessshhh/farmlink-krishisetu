from django.urls import path
from . import views

urlpatterns = [
    # Home & Dashboard
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Notifications
    path('bookings/', views.booking_manager, name='booking_manager'),
    path('bookings/approve-eq/<int:id>/', views.approve_booking, name='approve_booking'),
    path('bookings/reject-eq/<int:id>/', views.reject_booking, name='reject_booking'),
    path('bookings/approve-crop/<int:id>/', views.approve_crop_order, name='approve_crop_order'),
    path('bookings/reject-crop/<int:id>/', views.reject_crop_order, name='reject_crop_order'),

    # Equipment
    path('equipment/', views.equipment_list, name='equipment_list'),
    path('equipment/<int:id>/', views.equipment_detail, name='equipment_detail'),
    path('equipment/add/', views.add_equipment, name='add_equipment'),
    path('equipment/my-listings/', views.my_listings, name='my_listings'),
    # Edit/Delete Equipment
    path('equipment/edit/<int:id>/', views.edit_equipment, name='edit_equipment'),
    path('equipment/delete/<int:id>/', views.delete_equipment, name='delete_equipment'),
    
    # Crops
    path('crops/', views.crop_list, name='crop_list'),
    path('crops/<int:id>/', views.crop_detail, name='crop_detail'),
    path('crops/sell/', views.sell_crop, name='sell_crop'),
    path('crops/my-shop/', views.my_shop, name='my_shop'),
    # Edit/Delete Crops
    path('crops/edit/<int:id>/', views.edit_crop, name='edit_crop'),
    path('crops/delete/<int:id>/', views.delete_crop, name='delete_crop'),
]