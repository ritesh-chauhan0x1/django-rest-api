# Django REST API Example (views.py)
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views import View
import json

# In-memory data store
DATA = [
    {"id": 1, "name": "Alice", "score": 90},
    {"id": 2, "name": "Bob", "score": 80},
    {"id": 3, "name": "Charlie", "score": 85},
]

def get_all(request):
    return JsonResponse(DATA, safe=False)

@csrf_exempt
def add_entry(request):
    if request.method == 'POST':
        try:
            body = json.loads(request.body)
            new_id = max([d["id"] for d in DATA]) + 1
            entry = {"id": new_id, "name": body["name"], "score": body["score"]}
            DATA.append(entry)
            return JsonResponse(entry, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)
    return JsonResponse({"error": "POST required"}, status=405)

# Class-based view for demonstration
class EntryView(View):
    def get(self, request):
        return JsonResponse(DATA, safe=False)
    def post(self, request):
        return add_entry(request)

# URL patterns (add to urls.py)
# from django.urls import path
# from .views import get_all, add_entry, EntryView
# urlpatterns = [
#     path('api/all/', get_all),
#     path('api/add/', add_entry),
#     path('api/entries/', EntryView.as_view()),
# ]

# This file demonstrates basic GET/POST endpoints and a class-based view.
# For a full project, add this to a Django app and wire up the urls.
