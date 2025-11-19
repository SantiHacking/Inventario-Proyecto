from django.shortcuts import render, redirect
from django.views import generic
from django.urls import reverse_lazy
from .models import User, Station, Bike, Rental
from .forms import UserForm, StationForm, BikeForm, RentalForm


# USERS
class UserListView(generic.ListView):
    model = User
    template_name = 'bikes/user_list.html'
    context_object_name = 'users'


class UserCreateView(generic.CreateView):
    model = User
    form_class = UserForm
    template_name = 'bikes/user_form.html'


class UserUpdateView(generic.UpdateView):
    model = User
    form_class = UserForm
    template_name = 'bikes/user_form.html'


class UserDeleteView(generic.DeleteView):
    model = User
    template_name = 'bikes/user_confirm_delete.html'
    success_url = reverse_lazy('bikes:user_list')


# STATIONS
class StationListView(generic.ListView):
    model = Station
    template_name = 'bikes/station_list.html'
    context_object_name = 'stations'


class StationCreateView(generic.CreateView):
    model = Station
    form_class = StationForm
    template_name = 'bikes/station_form.html'


class StationUpdateView(generic.UpdateView):
    model = Station
    form_class = StationForm
    template_name = 'bikes/station_form.html'


class StationDeleteView(generic.DeleteView):
    model = Station
    template_name = 'bikes/station_confirm_delete.html'
    success_url = reverse_lazy('bikes:station_list')


# BIKES
class BikeListView(generic.ListView):
    model = Bike
    template_name = 'bikes/bike_list.html'
    context_object_name = 'bikes'


class BikeCreateView(generic.CreateView):
    model = Bike
    form_class = BikeForm
    template_name = 'bikes/bike_form.html'


class BikeUpdateView(generic.UpdateView):
    model = Bike
    form_class = BikeForm
    template_name = 'bikes/bike_form.html'


class BikeDeleteView(generic.DeleteView):
    model = Bike
    template_name = 'bikes/bike_confirm_delete.html'
    success_url = reverse_lazy('bikes:bike_list')


# RENTALS
def rental_list(request):
    rentals = Rental.objects.all()
    return render(request, 'bikes/rental_list.html', {'rentals': rentals})


def rental_create(request):
    if request.method == 'POST':
        form = RentalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('bikes:rental_list')
    else:
        form = RentalForm()

    return render(request, 'bikes/rental_form.html', {'form': form})
