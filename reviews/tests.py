from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase

from movies.models import Movie
from reviews.models import Review
from django.urls import reverse

UserModel = get_user_model()


class ReviewModelTest(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(email='test@test.com', password='testpassword')

        self.movie = Movie.objects.create(
            title='Love Actually',
            picture='movies/test.jpg',
            description=' It is all about Love Actually',
            year=2003,
            user=self.user,
        )

    def test_create_review(self):
        review = Review.objects.create(
            review='A great romantic comedy!',
            movie=self.movie,
            user=self.user,
            rating=5,
        )

        self.assertEqual(review.rating, 5)
        self.assertEqual(review.movie, self.movie)
        self.assertEqual(review.user, self.user)


    def test_cannot_review_same_movie_twice(self):
        Review.objects.create(
            review='A great romantic comedy!',
            movie=self.movie,
            user=self.user,
            rating=5,
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Review.objects.create(
                    review='Lovely!',
                    movie=self.movie,
                    user=self.user,
                    rating=4,
                )

    def test_review_str(self):
        review = Review.objects.create(
            review='A great romantic comedy!',
            movie=self.movie,
            user=self.user,
            rating=5,
        )

        self.assertEqual(str(review), 'Love Actually - test@test.com')


    def test_review_create_requires_login(self):
        url = reverse('review-create', kwargs={'pk': self.movie.pk})

        response = self.client.get(url)

        self.assertEqual(response.status_code, 302)


    def test_user_cannot_edit_another_users_review(self):
        review = Review.objects.create(
            movie=self.movie,
            user=self.user,
            rating=5,
            review='A great romantic comedy!',
        )

        other_user = UserModel.objects.create_user(
            email='other@test.com',
            password='testpass',
        )

        self.client.force_login(other_user)

        url = reverse(
            'review-edit',
            kwargs={'pk': self.movie.pk, 'review_id': review.pk}
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)


    def test_user_cannot_delete_another_users_review(self):
        review = Review.objects.create(
            movie=self.movie,
            user=self.user,
            rating=5,
            review='A great romantic comedy!',
        )

        other_user = UserModel.objects.create_user(
            email='other@test.com',
            password='testpass',
        )

        self.client.force_login(other_user)

        url = reverse(
            'review-delete',
            kwargs={'pk': self.movie.pk, 'review_id': review.pk}
        )

        response = self.client.get(url)

        self.assertEqual(response.status_code, 404)