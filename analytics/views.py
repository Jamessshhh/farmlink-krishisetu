from django.shortcuts import render
from django.contrib.auth.decorators import login_required
import requests
import datetime
import random

# --- WEATHER DASHBOARD VIEW ---
@login_required
def weather_dashboard(request):
    # Default location
    location = 'Kathmandu'
    
    # SAFER CHECK: Try to get location, district, or city from profile
    if hasattr(request.user, 'profile'):
        profile = request.user.profile
        # Try finding a valid location field
        if getattr(profile, 'location', None):
            location = profile.location
        elif getattr(profile, 'district', None):
            location = profile.district
        elif getattr(profile, 'city', None):
            location = profile.city

    # OpenWeatherMap API
    api_key = 'b1b15e88fa797225412429c1c50c122a1' 
    url = f'http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric'

    weather_data = None
    alert = None

    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather_data = {
                'city': data['name'],
                'temperature': round(data['main']['temp']),
                'condition': data['weather'][0]['main'],
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['icon'],
                'humidity': data['main']['humidity'],
                'wind_speed': data['wind']['speed'],
            }
            
            # Simple Alerts
            cond = weather_data['condition'].lower()
            if 'rain' in cond:
                alert = "🌧️ Heavy Rain Alert: Delay pesticide spraying."
            elif 'clear' in cond and weather_data['temperature'] > 30:
                alert = "☀️ Heat Stress: Ensure irrigation."
            else:
                alert = "✅ Good conditions for field work."
                
    except Exception as e:
        print(f"Weather API Error: {e}")

    context = {
        'weather': weather_data,
        'alert': alert,
        'today': datetime.date.today()
    }
    return render(request, 'analytics/weather_dashboard.html', context)
# --- DIET PRICE PREDICTOR (No Heavy Libraries) ---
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
        
        # 1. Base Price
        base = MARKET_RATES.get(selected_crop, 100)

        # 2. Location Logic
        loc_factor = 1.0
        if selected_location in ['Kathmandu', 'Pokhara', 'Lalitpur']:
            loc_factor = 1.25
        elif selected_location in ['Chitwan', 'Jhapa']:
            loc_factor = 0.90

        # 3. Random Variation
        variation = random.uniform(0.95, 1.05)
        
        predicted_price = round(base * loc_factor * variation, 2)

    return render(request, 'analytics/price_prediction.html', {
        'predicted_price': predicted_price,
        'selected_crop': selected_crop,
        'selected_location': selected_location
    })