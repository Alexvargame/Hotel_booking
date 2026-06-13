from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


from hotel_booking.hotel_booking_apps.hotels.models import Hotel
from hotel_booking.hotel_booking_apps.users.models import BaseUser

class Review(models.Model):
    user = models.ForeignKey(BaseUser, related_name='reviews_added', on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, related_name='reviews', on_delete=models.CASCADE)
    comment = models.TextField()
    rating = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'

    def __str__(self):
        return f"{self.user}_{self.hotel}"

