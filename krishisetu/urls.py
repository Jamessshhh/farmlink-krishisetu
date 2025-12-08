from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # User Auth (Login/Register)
    path('', include('users.urls')),

    # Marketplace (Dashboard, Equipment, Crops)
    path('', include('marketplace.urls')),

    # Analytics (AI & Weather) <--- THIS IS CRITICAL
    path('analytics/', include('analytics.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)