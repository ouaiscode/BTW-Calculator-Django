from django.urls import path
from . import views

urlpatterns = [
    path('', views.btw_berekening, name='btw_berekening'),
]