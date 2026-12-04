from django.contrib.auth.models import User
from rest_framework.test import APITestCase

class AuthViewTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')

    def test_login_success(self):
        response = self.client.post('/api/login/', {'username': 'testuser', 'password': 'testpass123'}, format='json')
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.json()['username'], 'testuser')

    def test_login_with_wrong_username(self):
        response = self.client.post('/api/login/', {'username': 'testuser', 'password': 'wrongpassword'}, format='json')
        self.assertEqual(response.status_code,400)


    def test_logout(self):
        self.client.force_login(self.user)
        self.client.post('/api/logout/')
        response = self.client.get('/api/me/')
        self.assertEqual(response.status_code, 401)




    def test_me_unauthenticated(self):
        response = self.client.get('/api/me/')
        self.assertEqual(response.status_code,401)

    def test_me_authenticated(self):
        self.client.force_login(self.user)
        response = self.client.get('/api/me/')
        self.assertEqual(response.status_code,200)
        self.assertEqual(response.json()['username'], 'testuser')


    def test_change_password_unauthenticated(self):
        response = self.client.post('/api/change-password/', {
            'old_password': 'testpass123',
            'new_password': 'newsecurepass456',
        }, format = 'json')
        self.assertEqual(response.status_code,401)

    def test_change_password_wrong_old_password(self):
        self.client.force_login(self.user)
        response = self.client.post('/api/change-password/', {
            'old_password': 'wrongpassword',
            'new_password': 'newsecurepass456',
            }, format='json')
        self.assertEqual(response.status_code,400)


    def test_change_password_success(self):
        self.client.force_login(self.user)
        response = self.client.post('/api/change-password/', {
            'old_password': 'testpass123',
            'new_password': 'newsecurepass456',
        }, format = 'json')
        self.assertEqual(response.status_code,200)

        # session should still be valid

        me_response = self.client.get('/api/me/')
        self.assertEqual(me_response.status_code,200)

        self.client.logout()
        login_response = self.client.post('/api/login/', {
            'username': 'testuser',
            'password': 'newsecurepass456'
        }, format = 'json')
        self.assertEqual(login_response.status_code,200)

