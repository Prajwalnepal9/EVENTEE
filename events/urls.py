from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.home, name='home'),
    path('events/', views.event_list, name='event_list'),
    path('events/create/', views.event_create, name='event_create'),
    path('events/<slug:slug>/edit/', views.event_update, name='event_update'),
    path('events/<slug:slug>/delete/', views.event_delete, name='event_delete'),
    path('events/<slug:slug>/', views.event_detail, name='event_detail'),
    path('search/', views.search_events, name='search'),
]