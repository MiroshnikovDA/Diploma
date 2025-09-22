from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import CreateView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db import IntegrityError, transaction

from .models import Ride, Booking, Profile, Park, Developer, Type
from .forms import BookingForm, UserUpdateForm, ProfileUpdateForm


def home(request):
    rides = Ride.objects.all()
    type_filter = request.GET.get('type')
    park_filter = request.GET.get('park')

    if type_filter:
        rides = rides.filter(types__id=type_filter)
    if park_filter:
        rides = rides.filter(park__id=park_filter)

    return render(request, 'ride/home.html', {'rides': rides})


def ride_detail(request, slug):
    ride = get_object_or_404(Ride, slug=slug)
    sessions = ride.sessions.order_by('start_time')
    return render(request, 'ride/ride_detail.html', {'ride': ride, 'sessions': sessions})


class BookingCreateView(LoginRequiredMixin, CreateView):
    model = Booking
    form_class = BookingForm
    template_name = 'ride/booking_form.html'
    success_url = reverse_lazy('ride:my_bookings')

    def form_valid(self, form):
        form.instance.user = self.request.user
        try:
            with transaction.atomic():
                return super().form_valid(form)
        except IntegrityError:
            # Если бронь уже существует, увеличиваем количество
            booking = Booking.objects.get(user=self.request.user, session=form.instance.session)
            booking.quantity += form.instance.quantity
            booking.save()
            return redirect(self.success_url)


@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related('session__ride', 'session__park')
    return render(request, 'ride/my_bookings.html', {'bookings': bookings})


@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            return redirect('ride:profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)

    # Все бронирования текущего пользователя
    bookings = Booking.objects.filter(user=request.user).select_related('session__ride', 'session__park')

    return render(request, 'ride/profile.html', {
        'u_form': u_form,
        'p_form': p_form,
        'bookings': bookings,
    })


def home(request):
    rides = Ride.objects.all()
    type_filter = request.GET.get('type')
    park_filter = request.GET.get('park')
    developer_filter = request.GET.get('developer')

    if type_filter:
        rides = rides.filter(types__id=type_filter)
    if park_filter:
        rides = rides.filter(park__id=park_filter)
    if developer_filter:
        rides = rides.filter(developers__id=developer_filter)

    context = {
        'rides': rides,
        'parks': Park.objects.all(),
        'types': Type.objects.all(),
        'developers': Developer.objects.all(),
    }
    return render(request, 'ride/home.html', context)