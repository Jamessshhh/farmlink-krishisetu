from django.shortcuts import render
from django.contrib.auth.decorators import login_required
import random

# --- HARDCODED MARKET RATES (No Database needed) ---
MARKET_RATES = {
    'Rice (Mota)': 55, 'Rice (Basmati)': 140, 'Wheat': 45, 'Maize': 35,
    'Millet (Kodo)': 55, 'Buckwheat (Fapar)': 80, 'Naked Barley (Uwa)': 250,
    'Potato (Red)': 50, 'Tomato (Local)': 70, 'Onion (Dry)': 95,
    'Apple (Mustang)': 250, 'Apple (Jumla)': 220, 'Banana': 70,
    'Large Cardamom (Alaichi)': 1200, 'Jimbu': 2500, 'Yarsagumba': 2500000
}

@login_required
def price_prediction(request):
    predicted_price = None
    selected_crop = None
    selected_location = None

    if request.method == 'POST':
        selected_crop = request.POST.get('crop')
        selected_location = request.POST.get('location')
        
        # 1. Get Base Price (Default to 100 if unknown)
        base = MARKET_RATES.get(selected_crop, 100)

        # 2. Apply Location Logic (Simple Multiplier)
        loc_factor = 1.0
        if selected_location in ['Kathmandu', 'Pokhara', 'Lalitpur']:
            loc_factor = 1.25  # Expensive cities
        elif selected_location in ['Chitwan', 'Jhapa']:
            loc_factor = 0.90  # Farming hubs

        # 3. Apply Random Variation (Simulation)
        variation = random.uniform(0.95, 1.05)
        
        predicted_price = round(base * loc_factor * variation, 2)

    return render(request, 'analytics/price_prediction.html', {
        'predicted_price': predicted_price,
        'selected_crop': selected_crop,
        'selected_location': selected_location
    })