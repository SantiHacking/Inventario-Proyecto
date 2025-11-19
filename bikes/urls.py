from django.urls import path
from . import views

app_name = 'bikes'

urlpatterns = [
    # USERS
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('users/add/', views.UserCreateView.as_view(), name='user_add'),
    path('users/<int:pk>/edit/', views.UserUpdateView.as_view(), name='user_edit'),
    path('users/<int:pk>/delete/', views.UserDeleteView.as_view(), name='user_delete'),

    # STATIONS
    path('stations/', views.StationListView.as_view(), name='station_list'),
    path('stations/add/', views.StationCreateView.as_view(), name='station_add'),
    path('stations/<int:pk>/edit/', views.StationUpdateView.as_view(), name='station_edit'),
    path('stations/<int:pk>/delete/', views.StationDeleteView.as_view(), name='station_delete'),

    # BIKES
    path('bikes/', views.BikeListView.as_view(), name='bike_list'),
    path('bikes/add/', views.BikeCreateView.as_view(), name='bike_add'),
    path('bikes/<int:pk>/edit/', views.BikeUpdateView.as_view(), name='bike_edit'),
    path('bikes/<int:pk>/delete/', views.BikeDeleteView.as_view(), name='bike_delete'),

    # RENTALS
    path('rentals/', views.rental_list, name='rental_list'),
    path('rentals/add/', views.rental_create, name='rental_add'),
]
