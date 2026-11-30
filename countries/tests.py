from django.contrib.auth.models import User
from countries.models import Country
from rest_framework.test import APITestCase
# Create your tests here.

class CountriesTestCase(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user1', password='testpass123')
        self.country = Country.objects.create(name='Testland', continent='Europe')

    #auth user can list countries
    def test_list_countries_authenticated(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/countries/')
        self.assertEqual(response.status_code, 200)


    # unauthenticated request should be rejected
    def test_list_countries_unauthenticated(self):
        response= self.client.get('/api/countries/')
        self.assertIn(response.status_code, [401, 403])


    # unpaginated view
    def test_list_all_countries_unpaginated(self):
        Country.objects.create(name='Otherland', continent='Asia')
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/countries/all/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)



    def test_list_countries_is_paginated(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/countries/')
        self.assertIn('results', response.data)
        self.assertIn('count', response.data)