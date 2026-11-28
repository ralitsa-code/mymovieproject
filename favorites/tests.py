from django.contrib.auth import get_user_model
from django.test import TestCase
from django.db import IntegrityError, transaction
from movies.models import Movie
from favorites.models import Favorite

UserModel = get_user_model()


class FavoriteModelTest(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(
            email='test@test.com',
            password='testpassword',
        )

        self.movie = Movie.objects.create(
            title='Love Actually',
            picture='movies/test.jpg',
            description='A great movie',
            year=2003,
            user=self.user,
        )
    def test_create_favorite(self):
        favorite = Favorite.objects.create(
            movie=self.movie,
            user=self.user,
        )

        self.assertEqual(favorite.movie, self.movie)
        self.assertEqual(favorite.user, self.user)


    def test_user_cannot_add_same_movie_twice(self):
        Favorite.objects.create(
            movie=self.movie,
            user=self.user,
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Favorite.objects.create(
                    movie=self.movie,
                    user=self.user,
                )
