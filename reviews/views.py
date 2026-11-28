from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from movies.models import Movie
from reviews.forms import ReviewForm, ReviewDeleteForm
from reviews.models import Review
from reviews.tasks import send_review_notification

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_create.html'

    def get_success_url(self):
        movie_pk = self.kwargs.get('pk')
        return reverse_lazy('movie-detail', kwargs={'pk': movie_pk})

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        movie = get_object_or_404(Movie, pk=self.kwargs.get('pk'))
        kwargs['movie'] = movie
        return kwargs

    def form_valid(self, form):
        response = super().form_valid(form)
        send_review_notification.delay(self.object.pk)
        return response

class ReviewUpdateView(LoginRequiredMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_update.html'
    pk_url_kwarg = 'review_id'

    def get_queryset(self):
        user_reviews = super().get_queryset().filter(user=self.request.user)
        return user_reviews

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        kwargs['movie'] = self.object.movie
        kwargs['instance'] = self.object
        return kwargs

    def get_success_url(self):
        return reverse_lazy(
            'movie-detail',
            kwargs={'pk': self.object.movie.pk}
        )

class ReviewDeleteView(LoginRequiredMixin, DeleteView):
    model = Review
    form_class = ReviewDeleteForm
    template_name = 'reviews/review_delete.html'
    pk_url_kwarg = 'review_id'

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        kwargs['movie'] = self.object.movie
        kwargs['instance'] = self.object
        return kwargs

    def get_success_url(self):
        return reverse_lazy('movie-detail', kwargs={'pk': self.object.movie.pk})




