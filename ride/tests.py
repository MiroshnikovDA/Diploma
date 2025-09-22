from django.test import TestCase, Client
from django.urls import reverse
from .models import Park, Ride

class SmokeTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.park = Park.objects.create(name="Test Park", slug="test-park")
        self.ride = Ride.objects.create(title="Test Ride", slug="test-ride", park=self.park)

    def test_home_status_code(self):
        resp = self.client.get(reverse('ride:home'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Test Ride")

    def test_ride_detail(self):
        resp = self.client.get(reverse('ride:ride_detail', args=[self.ride.slug]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Test Ride")