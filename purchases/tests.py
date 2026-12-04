from django.contrib.auth.models import User, Group
from rest_framework.test import APITestCase
from countries.models import Country
from purchases.models import Purchase, PurchasedItem

# Create your tests here.

class PurchaseCreateTests(APITestCase):
    def setUp(self):
        self.manager_group=Group.objects.create(name='Managers')
        self.manager=User.objects.create_user(username='manager1', password='testpass123')
        self.manager.groups.add(self.manager_group)
        self.country=Country.objects.create(name='Testland', continent='Europe')

    # test creating a purchase with manager
    def test_create_purchase_with_items(self):
        self.client.force_authenticate(user=self.manager)
        payload = {
            'street_address': '123 Main St.',
            'city': 'Testville',
            'postal_code': '12345',
            'country': self.country.id,
            'purchase_date': '2026-11-29',
            'items': [
                { 'product_name': 'Test Book', 'quantity': 2, 'unit_price': '9.99'}
            ]
        }

        response = self.client.post('/api/purchases/', payload, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['price'], '19.98')
    def test_create_purchase_with_multiple_items(self):
        self.client.force_authenticate(user=self.manager)
        payload = {
            'street_address': '123 Main St.',
            'city': 'Testville',
            'postal_code': '12345',
            'country': self.country.id,
            'purchase_date': '2026-11-29',
            'items': [
                { 'product_name': 'Test Book', 'quantity': 2, 'unit_price': '9.99'},
                {'product_name': 'Test Pen', 'quantity': 3, 'unit_price': '1.50'}

            ]
            }
        response = self.client.post('/api/purchases/', payload, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['price'], '24.48')


    # managers cant create purchases without items
    def test_create_purchase_without_items(self):
        self.client.force_authenticate(user=self.manager)
        payload = {
            'street_address': '123 Main St.',
            'city': 'Testville',
            'postal_code': '12345',
            'country': self.country.id,
            'purchase_date': '2026-11-29',
            'items': []
        }
        response = self.client.post('/api/purchases/', payload, format='json')
        self.assertEqual(response.status_code, 400)


    # test non-managers if they can do purchases
    def test_non_manager_cannot_create_purchase(self):
        employee = User.objects.create_user(username='employee1', password='testpass123')
        self.client.force_authenticate(user=employee)
        payload = {
            'street_address': '123 Main St.',
            'city': 'Testville',
            'postal_code': '12345',
            'country': self.country.id,
            'purchase_date': '2026-11-29',
            'items': [
                { 'product_name': 'Test Book', 'quantity': 2, 'unit_price': '5.99'}

            ]
        }
        response = self.client.post('/api/purchases/', payload, format='json')
        self.assertEqual(response.status_code, 403)

    # n+1 query problem
    def test_purchase_list_query_count(self):
        self.client.force_authenticate(user=self.manager)
        for i in range(3):
            purchase = Purchase.objects.create(
                street_address=f'{i} Main St.',
                city='Testville',
                postal_code='12345',
                country=self.country,
                purchase_date='2026-11-29',
                price='9.99',
            )
            PurchasedItem.objects.create(purchase=purchase, product_name='Book', quantity=1, unit_price='5.99')

        with self.assertNumQueries(3):
            response = self.client.get('/api/purchases/')
        self.assertEqual(response.status_code, 200)


    # non-managers can still read purchases
    def test_employee_can_list_purchases(self):
        employee = User.objects.create_user(username='employee2', password='testpass123')
        self.client.force_authenticate(user=employee)
        response = self.client.get('/api/purchases/')
        self.assertEqual(response.status_code, 200)


