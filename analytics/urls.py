from django.urls import path
from . import views

urlpatterns = [
    # This matches {% url 'price_prediction' %}
    path('prediction/', views.price_prediction, name='price_prediction'),

    # This matches {% url 'weather_dashboard' %}
    path('weather/', views.weather_dashboard, name='weather_dashboard'),
]