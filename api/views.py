from django.http import JsonResponse
from .models import Lap
import json

def save_lap(request):
    if request.method == "POST":
        data = json.loads(request.body)
        Lap.objects.create(time=data["time"])
        return JsonResponse({"status": "saved"})
    from django.http import JsonResponse
from .models import Lap

def get_laps(request):
    laps = Lap.objects.all().order_by('-id')  # latest first

    data = []
    for lap in laps:
        data.append({
            "time": lap.time,
            "created_at": lap.created_at
        })

    return JsonResponse(data, safe=False)