import os
import sys

# Add the project root to the python path
path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if path not in sys.path:
    sys.path.append(path)

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'krishisetu.settings')

application = get_wsgi_application()

# Critical for Vercel
app = application