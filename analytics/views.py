from django.shortcuts import render
from django.contrib.auth.decorators import login_required
import os
import requests
import datetime
import random

# --- WEATHER DASHBOARD VIEW ---
@login_required
def weather_dashboard(request):
    location = 'Kathmandu' # Default

    # 1. Check Search Bar
    if request.GET.get('city'):
        location = request.GET.get('city')
    # 2. Check User Profile (Safe Mode)
    elif hasattr(request.user, 'profile'):
        if getattr(request.user.profile, 'location', None):
            location = request.user.profile.location
        elif getattr(request.user.profile, 'district', None):
            location = request.user.profile.district

    # 3. Try Real API
    api_key = os.environ.get('OPENWEATHER_API_KEY', '')
    url = f'http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric'

    weather_data = None
    alert = None

    try:
        response = requests.get(url, timeout=3)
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
    except Exception as e:
        print(f"Weather API Error: {e}")

    # 4. FORCE BACKUP: If API failed, create Fake Data
    if not weather_data:
        weather_data = {
            'city': location.title(),
            'temperature': random.randint(22, 30),
            'condition': 'Sunny',
            'description': 'clear sky (simulated)',
            'icon': '01d',
            'humidity': 60,
            'wind_speed': 5,
        }
        alert = "⚠️ API Error: Showing simulated data."

    # 5. Generate Alerts
    if not alert: 
        if 'rain' in weather_data['condition'].lower():
            alert = "🌧️ Heavy Rain Alert: Delay pesticide spraying."
        else:
            alert = "✅ Good conditions for field work."

    # Variable name is 'weather'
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