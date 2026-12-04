from django.test import TestCase
from django.core.management import call_command
from countries.models import Country
from purchases.models import Purchase, PurchasedItem


# Create your tests here.
class MockDataSimulatorTests(TestCase):
    def test_command_seeds_countries_purchases_and_items(self):
        call_command('mock_data_simulator')
        self.assertEqual(Country.objects.count(), 193)
        self.assertGreaterEqual(PurchasedItem.objects.count(), 1000)
        self.assertEqual(Purchase.objects.all().count(), 1000)