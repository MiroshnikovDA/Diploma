from django.contrib import admin
from .models import Type, Developer, Passenger, Ride, Park, Session, Booking

@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(Developer)
class DeveloperAdmin(admin.ModelAdmin):
    search_fields = ('company_name',)

@admin.register(Passenger)
class PassengerAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_date', 'rating', 'park')
    list_filter = ('types', 'passengers', 'park')
    search_fields = ('title', 'developers__company_name')
    filter_horizontal = ('types', 'passengers', 'developers')

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('ride', 'start_time', 'park', 'price')
    list_filter = ('start_time', 'park')
    search_fields = ('ride__title',)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('user', 'session', 'quantity', 'status', 'booked_at')
    list_filter = ('status', 'booked_at')
    search_fields = ('user__username', 'session__ride__title')

@admin.register(Park)
class ParkAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'opening_time', 'closing_time')
    prepopulated_fields = {'slug': ('name',)}

