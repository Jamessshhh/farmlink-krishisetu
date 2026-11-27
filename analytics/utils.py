import os
import requests

def get_weather_forecast(city=None, lat=None, lon=None):
    API_KEY = os.environ.get("ad574d500e8afe03c826bee2296669ad", "")
    BASE_URL = "https://api.openweathermap.org/data/2.5/forecast"
    
    # LOGIC: If we have coordinates, use them. Otherwise, use city.
    params = {
        'appid': API_KEY,
        'units': 'metric'
    }
    
    if lat and lon:
        params['lat'] = lat
        params['lon'] = lon
    else:
        params['q'] = city

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()
        
        if data.get('cod') != "200":
            return None, [], None

        # Extract the city name from the GPS result (e.g., GPS says "27.7, 85.3" -> API says "Kathmandu")
        detected_city = data.get('city', {}).get('name', city)

        forecast_list = []
        alerts = []

        for item in data['list'][:5]:
            weather_condition = item['weather'][0]['main']
            temp = round(item['main']['temp'])
            humidity = item['main']['humidity']
            wind_speed = round(item['wind']['speed'], 1)
            time = item['dt_txt']
            rain_vol = item.get('rain', {}).get('3h', 0)

            forecast_list.append({
                'time': time,
                'condition': weather_condition,
                'temp': temp,
                'humidity': humidity,
                'wind': wind_speed,
                'rain_vol': rain_vol,
                'icon': item['weather'][0]['icon']
            })

            # --- RISK LOGIC ---
            if temp > 28 and humidity > 80:
                if "fungal_risk" not in str(alerts):
                    alerts.append("🍄 Fungal Risk Alert: High heat & humidity. Monitor for blight.")

            if wind_speed > 15:
                if "wind_risk" not in str(alerts):
                    alerts.append("💨 Spraying Alert: High winds. Avoid pesticide spraying.")
            
            if "Rain" in weather_condition or rain_vol > 0:
                if "rain_risk" not in str(alerts):
                    alerts.append("🌧️ Rain Alert: Irrigation not recommended.")

        if not alerts:
            alerts.append("✅ Conditions are safe for standard farming activities.")

        return forecast_list, alerts, detected_city

    except Exception as e:
        print(f"Error: {e}")
        return None, [], None