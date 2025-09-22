from django.urls import path
from . import views

app_name = 'ride'

urlpatterns = [
    path('', views.home, name='home'),
    path('booking/create/', views.BookingCreateView.as_view(), name='booking_create'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('profile/', views.profile, name='profile'),  # <-- добавляем сюда
    path('<slug:slug>/', views.ride_detail, name='ride_detail'),
]