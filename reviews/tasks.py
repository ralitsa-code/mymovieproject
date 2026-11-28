from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from reviews.models import Review

@shared_task
def send_review_notification(review_id):
    review = Review.objects.get(pk=review_id)
    subject = f'New review for {review.movie}'
    message = (
        f'User: {review.user}\n'
        f'Movie: {review.movie}\n'
        f'Rating: {review.rating}/5\n'
        f'Review: {review.review}'
    )
    send_mail(
        subject=subject,
        message=message,
        from_email=None,
        recipient_list=[settings.COMPANY_EMAIL],
    )

