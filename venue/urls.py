from django.urls import path
from . import views

app_name = 'venues'

urlpatterns = [
    path('<int:pk>/', views.venue_detail, name='venue_detail'),
]