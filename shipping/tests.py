from django.contrib.auth.models import User, Group
from rest_framework.test import APITestCase


# Create your tests here.
class ShippingStatusTests(APITestCase):
    def setUp(self):
        self.manager_group=Group.objects.create(name='Managers')
        self.manager = User.objects.create_user(username='manager1', password='testpass123')
        self.manager.groups.add(self.manager_group)

    # test if manager can get the shipping status
    def test_manager_can_get_shipping_status(self):
        self.client.force_authenticate(user=self.manager)
        response= self.client.get('/api/shipping-status/TRACK646850/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['carrier'], 'DHL')

    # none manager gets block
    def test_none_manager_cannot_get_shipping_status(self):
        employee= User.objects.create_user(username='employee1', password='testpass123')
        self.client.force_authenticate(user=employee)
        response= self.client.get('/api/shipping-status/TRACK646850/')
        self.assertEqual(response.status_code, 403)


    # uknown tracking number returns 404
    def test_unknown_tracking_number_returns_404(self):
        self.client.force_authenticate(user=self.manager)
        response= self.client.get('/api/shipping-status/NOTAREALCODE/')
        self.assertEqual(response.status_code, 404)