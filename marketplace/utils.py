import datetime

def get_seasonal_insight():
    month = datetime.datetime.now().month
    
    # DEFAULT (Fallback)
    context = {
        'season': 'Unknown',
        'plant': 'Seasonal Vegetables',
        'harvest': 'Previous Crops',
        'alert': 'Monitor weather conditions',
        'market_trend': 'Local Vegetables',
        'tip': 'Keep soil moisture balanced.'
    }

    # WINTER (Dec, Jan, Feb)
    if month in [12, 1, 2]:
        context = {
            'season': 'Winter (Rabi)',
            'plant': 'Wheat, Mustard, Lentils, Potato',
            'harvest': 'Late Paddy, Sugarcane',
            'alert': '❄️ Frost risk in high hills & Terai fog.',
            'market_trend': 'Tomato (High Demand)',
            'tip': 'Rotate crops! Legumes (Lentils) restore soil Nitrogen after Rice.'
        }

    # SPRING / PRE-MONSOON (Mar, Apr, May)
    elif month in [3, 4, 5]:
        context = {
            'season': 'Spring (Pre-Monsoon)',
            'plant': 'Maize (Ghoga), Chaite Dhan, Pumpkin',
            'harvest': 'Wheat, Mustard, Lentils',
            'alert': '☄️ Hailstorm risk! Protect seedlings.',
            'market_trend': 'Cucumber & Leafy Greens',
            'tip': 'Deep ploughing now kills soil pests exposed to the sun.'
        }

    # MONSOON / SUMMER (Jun, Jul, Aug, Sep)
    elif month in [6, 7, 8, 9]:
        context = {
            'season': 'Monsoon (Kharif)',
            'plant': 'Main Paddy (Rice), Millet',
            'harvest': 'Maize (in hills)',
            'alert': '🌧️ Flood & Landslide risk. Ensure drainage.',
            'market_trend': 'Okra & Eggplant (Cheap)',
            'tip': 'Harvest rainwater! It is the purest source for irrigation.'
        }

    # AUTUMN (Oct, Nov)
    elif month in [10, 11]:
        context = {
            'season': 'Autumn (Harvest)',
            'plant': 'Winter Vegetables (Cauli, Cabbage)',
            'harvest': 'Main Paddy (Rice)',
            'alert': '🚜 Labour shortage expected during festivals.',
            'market_trend': 'Marigold & Fruits (Festival Peak)',
            'tip': 'Dry your grains well (below 12% moisture) before storage.'
        }

    return context