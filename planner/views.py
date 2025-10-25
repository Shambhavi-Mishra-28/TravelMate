from django.shortcuts import render
from .models import Trip

# Create your views here.

def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')

def trips(request):
    trips = Trip.objects.all()
    return render(request, 'trips.html', context={'trips': trips})