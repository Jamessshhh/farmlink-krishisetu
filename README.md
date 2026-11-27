# FarmLink KrishiSetu 🚜🌾

**A smart agriculture marketplace for Nepal: rent farm equipment, sell crops, check local weather, and get indicative crop prices.**

[![Live Demo](https://img.shields.io/badge/demo-live-brightgreen)](https://farmlink-krishisetu.vercel.app)
![Django](https://img.shields.io/badge/Django-5.0-092E20?logo=django)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Deployed on Vercel](https://img.shields.io/badge/deployed-Vercel-black?logo=vercel)

**🔗 Live app: [farmlink-krishisetu.vercel.app](https://farmlink-krishisetu.vercel.app)**

Many Nepali farmers own machinery that sits idle for most of the year, while others cannot afford it. Selling produce usually means going through middlemen. KrishiSetu ("Agri-Bridge") connects the two sides directly, with an approval step so phone numbers are only shared once an owner or seller agrees.

## Features

### Two-sided marketplace
- **Equipment rental:** list tractors, harvesters, ploughs, sprayers and tools with a price per hour, location and photo. Others can browse, filter and request a booking for a date range.
- **Crop sales:** farmers list produce with quantity (kg), price per kg and location. Buyers place orders for a quantity.
- **Approval flow:** every booking and order starts as `PENDING`. The owner or seller approves or rejects it, and contact details appear in the booking manager only after approval.
- **Self-service management:** edit or delete your own listings, view "My Listings" and "My Shop", and track requests from one booking manager page.

### Digital farmer profile
- Registration and login, with a profile holding farm name, user type (Farmer / Equipment Owner / Both), phone, address, district and photo.
- A dashboard that gathers your rentals, sales and requests in one place.

### Weather dashboard
- Current conditions from the OpenWeatherMap API for any city you search, defaulting to your profile location or district.
- Simple farming alerts (for example, a rain warning to delay spraying).
- If the API is unreachable or no key is configured, the page falls back to clearly labelled **simulated** data rather than failing.

### Crop price estimator
- Pick a crop and location to get an indicative price per kg.
- The **live app** uses a lightweight rule-based estimator (market rate × location factor × small variation) so it fits Vercel's serverless size limits.
- `analytics/build_ml.py` trains an experimental **Random Forest** model over 77 districts and 36 crop varieties (including Yarsagumba, Jimbu and Timur). It is trained on **synthetic data generated from hand-set market rates, seasonality and rainfall rules**, not on historical market records, and it is not wired into the deployed app. Treat all prices as illustrative, not as market forecasts.

## Tech stack

| Layer | Tools |
|---|---|
| Backend | Django 5.0, Gunicorn |
| Frontend | Django templates, Bootstrap 5, HTML/CSS/JS |
| Database | SQLite locally; PostgreSQL in production via `DATABASE_URL` (`dj-database-url`) |
| Media | Cloudinary (`django-cloudinary-storage`) |
| Static files | WhiteNoise |
| Weather | OpenWeatherMap API |
| ML (optional) | scikit-learn, pandas, NumPy |
| Hosting | Vercel (`@vercel/python`) |

## Getting started

### 1. Clone and install

```bash
git clone https://github.com/Jamessshhh/farmlink-krishisetu.git
cd farmlink-krishisetu

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Configure environment variables

Copy `.env.example` and set the values in your shell (or your own env tooling):

| Variable | Required | Purpose |
|---|---|---|
| `DJANGO_SECRET_KEY` | Production | Django secret key (a dev fallback is used if unset) |
| `DEBUG` | No | `True` by default; set `False` in production |
| `OPENWEATHER_API_KEY` | For live weather | Free key from [openweathermap.org](https://openweathermap.org/api) |
| `DATABASE_URL` | Production | PostgreSQL connection string; SQLite is used if unset |
| `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` | For image uploads | Media storage |

```bash
export OPENWEATHER_API_KEY=your_key_here
```

### 3. Set up the database and run

```bash
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin
python manage.py runserver
```

Open <http://127.0.0.1:8000>.

### 4. (Optional) Train the experimental price model

```bash
pip install pandas numpy scikit-learn
python analytics/build_ml.py
```

This regenerates `analytics/price_model.pkl` and `analytics/encoders.pkl`.

## Deployment (Vercel)

The repo includes a `vercel.json` that serves the Django WSGI app. Set the environment variables above in the Vercel project settings. Use a hosted PostgreSQL database (for example Neon) and Cloudinary, because Vercel's filesystem is read-only.

## Project structure

```text
farmlink_project/
├── manage.py
├── vercel.json              # Vercel build and routing
├── requirements.txt
├── krishisetu/              # Project config (settings, urls, wsgi/asgi)
├── marketplace/             # Equipment, bookings, crop listings, orders, dashboard
│   ├── models.py            # Equipment, Booking, CropListing, CropOrder
│   ├── views.py / urls.py / forms.py
│   └── templates/marketplace/
├── users/                   # Registration, login, farmer profile
│   ├── models.py            # Profile (user type, phone, district, photo)
│   └── templates/users/
└── analytics/               # Weather and price estimation
    ├── views.py             # Weather dashboard and price estimator
    ├── utils.py             # OpenWeatherMap forecast helper
    ├── build_ml.py          # Experimental Random Forest training script
    └── templates/analytics/
```

## Roadmap

- Train the price model on real market data (for example Kalimati wholesale prices) and wire it into the app
- Multi-day forecast and GPS-based location on the weather page
- Nepali language support
- Automated tests for booking and order approval flows
- Ratings and reviews for owners and sellers

## Author

**Ritesh Mahara** · [@Jamessshhh](https://github.com/Jamessshhh)

## License

Add a `LICENSE` file (MIT is a common choice) before reusing or distributing this project.