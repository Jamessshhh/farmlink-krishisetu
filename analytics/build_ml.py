import pandas as pd
import numpy as np
import random
import pickle
import os
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder

# 1. SETUP PATHS
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYTICS_DIR = os.path.join(BASE_DIR, 'analytics')
if not os.path.exists(ANALYTICS_DIR): os.makedirs(ANALYTICS_DIR)

MODEL_PATH = os.path.join(ANALYTICS_DIR, 'price_model.pkl')
ENCODER_PATH = os.path.join(ANALYTICS_DIR, 'encoders.pkl')

print("🌱 1. Generating Lite Agricultural Dataset...")

# 2. DEFINE MARKET RATES (Average NPR/kg)
CROP_PRICES = {
    # CEREALS
    'Rice (Mota)': 55, 'Rice (Basmati)': 140, 'Wheat': 45, 'Maize': 35, 
    'Millet (Kodo)': 55, 'Buckwheat (Fapar)': 80, 'Naked Barley (Uwa)': 250, 
    'Amaranth (Marshe)': 220,
    # VEGETABLES
    'Potato (Red)': 50, 'Tomato (Local)': 70, 'Onion (Dry)': 95, 
    'Cauliflower': 60, 'Cabbage': 40, 'Radish': 35, 'Spinach (Saag)': 60,
    'Asparagus (Kurilo)': 450, 'Nettle (Sisnu)': 200, 'Bamboo Shoot (Tama)': 80,
    # FRUITS
    'Apple (Mustang)': 250, 'Apple (Jumla)': 220, 'Banana': 70, 'Orange (Suntala)': 110,
    'Lemon': 160, 'Mango (Maldaha)': 120,
    # SPICES & CASH
    'Large Cardamom (Alaichi)': 1200, 'Ginger (Aduwa)': 100, 'Garlic (Dry)': 220, 
    'Turmeric (Besar)': 150, 'Timur (Sichuan Pepper)': 1800, 'Jimbu': 2500,
    'Tea (Orthodox)': 500, 'Coffee (Green Bean)': 900, 'Yarsagumba': 2500000
}

CROPS = list(CROP_PRICES.keys())

# All 77 Districts
DISTRICTS = [
    'Achham', 'Arghakhanchi', 'Baglung', 'Baitadi', 'Bajhang', 'Bajura', 'Banke', 'Bara', 'Bardiya', 
    'Bhaktapur', 'Bhojpur', 'Chitwan', 'Dadeldhura', 'Dailekh', 'Dang', 'Darchula', 'Dhading', 
    'Dhankuta', 'Dhanusha', 'Dolakha', 'Dolpa', 'Doti', 'Gorkha', 'Gulmi', 'Humla', 'Ilam', 
    'Jajarkot', 'Jhapa', 'Jumla', 'Kailali', 'Kalikot', 'Kanchanpur', 'Kapilvastu', 'Kaski', 
    'Kathmandu', 'Kavrepalanchok', 'Khotang', 'Lalitpur', 'Lamjung', 'Mahottari', 'Makwanpur', 
    'Manang', 'Morang', 'Mugu', 'Mustang', 'Myagdi', 'Nawalparasi East', 'Nawalparasi West', 
    'Nuwakot', 'Okhaldhunga', 'Palpa', 'Panchthar', 'Parbat', 'Parsa', 'Pyuthan', 'Ramechhap', 
    'Rasuwa', 'Rautahat', 'Rolpa', 'Rukum East', 'Rukum West', 'Rupandehi', 'Salyan', 'Sankhuwasabha', 
    'Saptari', 'Sarlahi', 'Sindhuli', 'Sindhupalchok', 'Siraha', 'Solukhumbu', 'Sunsari', 'Surkhet', 
    'Syangja', 'Tanahun', 'Taplejung', 'Terhathum', 'Udayapur'
]

# REDUCED YEARS TO SAVE SPACE (This makes the file small)
YEARS = [2024] 
data = []

print(f"   -> Processing {len(CROPS)} varieties across {len(DISTRICTS)} districts...")

for year in YEARS:
    for month in range(1, 13):
        for district in DISTRICTS:
            loc_factor = 1.0
            if district in ['Manang', 'Mustang', 'Dolpa', 'Jumla', 'Humla']: loc_factor = 1.40 
            elif district in ['Kathmandu', 'Lalitpur', 'Kaski']: loc_factor = 1.20
            elif district in ['Jhapa', 'Chitwan', 'Bara', 'Parsa']: loc_factor = 0.90

            if 6 <= month <= 9: rain = random.uniform(250, 600)
            else: rain = random.uniform(0, 80)

            for crop in CROPS:
                base = CROP_PRICES[crop]
                seasonality = 1.0
                if 'Rice' in crop and month in [11, 12, 1]: seasonality = 0.8
                elif 'Apple' in crop and month in [9, 10, 11]: seasonality = 0.70
                elif 'Tomato' in crop and month in [7, 8, 9]: seasonality = 1.6
                
                shock = random.uniform(0.95, 1.05)
                price = base * seasonality * loc_factor * shock
                data.append([month, district, crop, rain, round(price, 2)])

df = pd.DataFrame(data, columns=['Month', 'District', 'Crop', 'Rainfall', 'Price'])
print(f"   -> Generated {len(df)} records.")

# 4. TRAIN (OPTIMIZED FOR DISK SPACE)
print("🧠 2. Training Lite Random Forest...")
le_crop = LabelEncoder()
df['Crop_Encoded'] = le_crop.fit_transform(df['Crop'])

le_dist = LabelEncoder()
df['District_Encoded'] = le_dist.fit_transform(df['District'])

X = df[['Month', 'District_Encoded', 'Crop_Encoded', 'Rainfall']]
y = df['Price']

# KEY CHANGE: n_estimators=10 (Very small forest)
# This reduces model size from ~1GB to ~10MB
model = RandomForestRegressor(n_estimators=10, max_depth=8, random_state=42, n_jobs=-1)
model.fit(X, y)

# 5. SAVE
print("💾 3. Saving Lite Model...")
with open(MODEL_PATH, 'wb') as f:
    pickle.dump(model, f)
with open(ENCODER_PATH, 'wb') as f:
    pickle.dump({'crop': le_crop, 'district': le_dist}, f)

print(f"✅ SUCCESS! Lite Model Saved.")