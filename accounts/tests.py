
from django.contrib.auth import get_user_model
from django.test import TestCase
from accounts.models import Profile

UserModel = get_user_model()


class AppUserManagerTest(TestCase):
    def test_create_user(self):
        user = UserModel.objects.create_user(email='test@test.com', password='testpassword')

        self.assertEqual(user.email, 'test@test.com')
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_user_password_is_hashed(self):
        user = UserModel.objects.create_user(email='test@test.com', password='testpassword')

        self.assertNotEqual(user.password, 'testpassword')
        self.assertTrue(user.check_password('testpassword'))

    def test_create_superuser(self):
        superuser = UserModel.objects.create_superuser(email='test@test.com', password='testpassword')

        self.assertTrue(superuser.is_active)
        self.assertTrue(superuser.is_staff)
        self.assertTrue(superuser.is_superuser)

    def test_profile_get_full_name(self):
        user = UserModel.objects.create_user(email='test@test.com', password='testpassword')

        profile = user.profile
        profile.first_name='Rali'
        profile.last_name='Dimitrova'
        profile.save()

        self.assertEqual(profile.get_full_name, 'Rali Dimitrova')


    def test_profile_is_created_automatically(self):
        user = UserModel.objects.create_user(email='test@test.com', password='testpassword')

        self.assertTrue(Profile.objects.filter(user=user).exists())


    def test_create_superuser_without_staff_raises_error(self):
        with self.assertRaises(ValueError):
            UserModel.objects.create_superuser(email='test@test.com', password='testpassword', is_staff=False)


    def test_profile_can_have_empty_names(self):
        user = UserModel.objects.create_user(email='test@test.com', password='testpassword')

        profile = user.profile

        self.assertIsNone(profile.first_name)
        self.assertIsNone(profile.last_name)
