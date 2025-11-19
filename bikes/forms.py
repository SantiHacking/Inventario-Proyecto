from django import forms
from .models import User, Station, Bike, Rental


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'


class StationForm(forms.ModelForm):
    class Meta:
        model = Station
        fields = '__all__'


class BikeForm(forms.ModelForm):
    class Meta:
        model = Bike
        fields = '__all__'


class RentalForm(forms.ModelForm):
    class Meta:
        model = Rental
        fields = '__all__'
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'end_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
