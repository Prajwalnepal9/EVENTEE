from django.urls import path
from . import views

app_name = 'organizers'

urlpatterns = [
    path('<int:pk>/', views.organizer_detail, name='organizer_detail'),
]