from django.urls import path
from .views import home, about, trips

urlpatterns = [
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('trips/', trips, name='trips')
]