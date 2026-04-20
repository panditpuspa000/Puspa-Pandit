from django.http import HttpResponse
from django.urls import path

def home(request):
    return HttpResponse("Welcome to Dristi Sewa!")

urlpatterns = [
    path('', home),  # This makes the home page show your text
]