from django.urls import path
from .views import save_lap

urlpatterns = [
    path('save-lap/', save_lap),
]
from django.urls import path
from .views import save_lap, get_laps

urlpatterns = [
    path('save-lap/', save_lap),
    path('get-laps/', get_laps),   # ✅ NEW
]