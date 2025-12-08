from django import forms
from .models import Equipment, CropListing

# Equipment Form (Keep this)
class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ['name', 'category', 'description', 'price_per_hour', 'location', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Describe condition, age, power, etc.'}),
            'location': forms.TextInput(attrs={'placeholder': 'e.g. Butwal, Ward 4'}),
        }

# --- NEW: CROP SELLING FORM ---
class CropForm(forms.ModelForm):
    class Meta:
        model = CropListing
        fields = ['crop_name', 'quantity_kg', 'price_per_kg', 'location', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Freshness, variety, harvest date...'}),
            'location': forms.TextInput(attrs={'placeholder': 'e.g. Mustang, Farm No. 5'}),
        }