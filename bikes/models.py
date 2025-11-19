from django.db import models
from django.urls import reverse


class User(models.Model):
    first_name = models.CharField(max_length=50)
    last_name  = models.CharField(max_length=50)
    id_number  = models.CharField(max_length=20, unique=True)
    phone      = models.CharField(max_length=20)
    email      = models.EmailField(unique=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Station(models.Model):
    name    = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    city    = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.city}"


class Bike(models.Model):
    TYPE_CHOICES = [
        ('Mountain', 'Montaña'),
        ('Urban', 'Urbana'),
        ('Electric', 'Eléctrica'),
    ]

    STATUS_CHOICES = [
        ('Available', 'Disponible'),
        ('Maintenance', 'Mantenimiento'),
        ('Rented', 'Alquilada'),
    ]

    code    = models.CharField(max_length=10, unique=True)
    type    = models.CharField(max_length=20, choices=TYPE_CHOICES)
    status  = models.CharField(max_length=20, choices=STATUS_CHOICES)
    station = models.ForeignKey(Station, on_delete=models.SET_NULL, null=True, related_name='bikes')

    def __str__(self):
        return f"{self.code} - {self.type}"


class Rental(models.Model):
    user          = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rentals')
    bike          = models.ForeignKey(Bike, on_delete=models.SET_NULL, null=True, related_name='rentals')
    start_station = models.ForeignKey(Station, on_delete=models.SET_NULL, null=True, related_name='rental_starts')
    end_station   = models.ForeignKey(Station, on_delete=models.SET_NULL, null=True, related_name='rental_ends')
    start_time    = models.DateTimeField()
    end_time      = models.DateTimeField(null=True, blank=True)
    cost          = models.DecimalField(max_digits=8, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"Alquiler de {self.user} ({self.bike})"
