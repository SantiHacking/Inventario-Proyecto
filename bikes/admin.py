from django.contrib import admin
from .models import User, Station, Bike, Rental

admin.site.register(User)
admin.site.register(Station)
admin.site.register(Bike)
admin.site.register(Rental)

