# FarmLink KrishiSetu 🚜🌾
### Bridging Technology and Agriculture for Nepal

**FarmLink KrishiSetu** is a comprehensive smart agriculture platform designed to empower farmers in Nepal. It combines a two-sided marketplace for equipment and crops with advanced AI analytics to modernize traditional farming practices.

---

## 🚀 Key Features

### 1. Two-Sided Marketplace 🚜
- **Equipment Rental:** Farmers can rent out idle tractors, harvesters, and tools to others.
- **Crop Sales:** Direct-to-consumer marketplace for fresh produce (Rice, Vegetables, Fruits).
- **Booking System:** Integrated approval system where owners accept/reject requests before contact details are revealed (Trust & Safety).

### 2. AI Price Intelligence 🤖
- **Price Predictor:** Uses a **Random Forest Machine Learning** model to forecast crop prices.
- **National Coverage:** Custom-trained on data for all **77 Districts** of Nepal.
- **Smart Logic:** Factors in seasonality, rainfall patterns, and regional transport costs for 50+ crop varieties (including Yarsagumba, Jimbu, and Timur).

### 3. Smart Weather Station 🌦️
- **Real-Time Data:** Fetches live weather and forecasts using the OpenWeatherMap API.
- **Risk Analysis:** Automatically generates farming alerts (e.g., "Heavy Rain: Delay Spraying").
- **GPS Integration:** Detects user location for hyper-local forecasts.

### 4. Digital Farmer Profile 🆔
- **Identity:** Digital ID card system for farmers.
- **Dashboard:** Centralized hub to manage rentals, sales, and analytics.

---

## 🛠️ Tech Stack

* **Backend:** Django (Python Web Framework)
* **Frontend:** Bootstrap 5, HTML5, CSS3, JavaScript
* **Database:** SQLite (Default)
* **AI/ML:** Scikit-Learn, Pandas, NumPy (Random Forest Regressor)
* **API:** OpenWeatherMap API

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally for testing or evaluation.

### 1. Clone the Repository
```bash
git clone [https://github.com/yourusername/farmlink-krishisetu.git](https://github.com/yourusername/farmlink-krishisetu.git)
cd farmlink-krishisetu

### 2. Create Virtual Environment
It is recommended to use a virtual environment to manage dependencies.

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate

###3. Install Dependencies
```bash
pip install django pandas numpy scikit-learn requests pillow

###4. Initialize Database
```bash
python manage.py makemigrations
python manage.py migrate

###5. 🧠 Train the AI Brain (Critical Step)
Before running the server, you must generate the machine learning model.

```bash
python analytics/build_ml.py
Wait for the message: ✅ SUCCESS! AI is ready for all 77 districts.

###6. Run the Server
```bash
python manage.py runserver

## 🤝 Project Structure

```text
farmlink_project/
│
├── manage.py                   # Django Command Line Utility
├── db.sqlite3                  # Database File (Stores Users, Equipment, Orders)
│
├── krishisetu/                 # Main Project Configuration
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py             # Global Settings (Installed Apps, Middleware)
│   ├── urls.py                 # Main URL Routing
│   └── wsgi.py
│
├── analytics/                  # AI & Weather Module
│   ├── build_ml.py             # Script to Generate & Train the AI Model
│   ├── price_model.pkl         # Trained Random Forest Model (The "Brain")
│   ├── encoders.pkl            # Encoders for Crop/District Labels
│   ├── urls.py                 # Analytics Routes
│   └── views.py                # Logic for Weather & Price Prediction
│
├── marketplace/                # Core Application Logic
│   ├── admin.py                # Admin Panel Config
│   ├── models.py               # Database Models (Equipment, Booking, CropListing)
│   ├── forms.py                # Forms for Listing/Editing Items
│   ├── urls.py                 # Marketplace Routes
│   ├── views.py                # Views for Dashboard, Rentals, Sales
│   └── templates/
│       └── marketplace/        # HTML Files (Home, Dashboard, Listings)
│
└── users/                      # Authentication System
    ├── models.py               # User Profile Extensions (if any)
    ├── views.py                # Login/Register Logic
    └── templates/
        └── users/              # Login/Register/Profile HTML Pages
