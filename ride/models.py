import os
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from PIL import Image  # для обработки аватара


def validate_image_size(value):
    filesize = value.size
    if filesize > 2 * 1024 * 1024:
        raise ValidationError("Максимальный размер 2 МБ")


def validate_image_extension(value):
    ext = os.path.splitext(value.name)[1].lower()
    valid_extensions = ['.jpg', '.jpeg', '.png']
    if ext not in valid_extensions:
        raise ValidationError(f"Недопустимое расширение файла: {ext}")


class Type(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Developer(models.Model):
    company_name = models.CharField(max_length=200)

    def __str__(self):
        return self.company_name


class Passenger(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Park(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    address = models.CharField(max_length=300, blank=True)
    opening_time = models.TimeField(null=True, blank=True)
    closing_time = models.TimeField(null=True, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Ride(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    release_date = models.DateField(null=True, blank=True)
    rating = models.FloatField(
        null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(10)]
    )
    types = models.ManyToManyField(Type, blank=True, related_name='rides')
    passengers = models.ManyToManyField(Passenger, blank=True, related_name='rides')
    developers = models.ManyToManyField(Developer, blank=True, related_name='rides')
    image = models.ImageField(
        upload_to='rides/', null=True, blank=True,
        validators=[validate_image_extension, validate_image_size]
    )
    park = models.ForeignKey(Park, on_delete=models.SET_NULL, null=True, blank=True, related_name='rides')

    class Meta:
        ordering = ['-release_date']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('ride:ride_detail', args=[self.slug])


class Session(models.Model):
    ride = models.ForeignKey(Ride, on_delete=models.CASCADE, related_name='sessions')
    start_time = models.DateTimeField()
    park = models.ForeignKey(Park, on_delete=models.CASCADE, related_name='sessions')
    price = models.DecimalField(max_digits=8, decimal_places=2)
    capacity = models.PositiveIntegerField(default=100)

    def __str__(self):
        return f"{self.ride.title} @ {self.start_time:%Y-%m-%d %H:%M}"


STATUS_CHOICES = [
    ('pending', 'В обработке'),
    ('confirmed', 'Подтверждено'),
    ('canceled', 'Отменено'),
]


class Booking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    session = models.ForeignKey(Session, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    booked_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    class Meta:
        unique_together = ('user', 'session')

    def __str__(self):
        return f"{self.user} - {self.session} - {self.quantity}"


# 🔹 Новая модель профиля
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=True,
        null=True,
        default=None
    )

    def __str__(self):
        return f"Profile of {self.user.username}"