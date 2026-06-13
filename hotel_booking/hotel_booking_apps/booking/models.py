from django.db import models
from django.core.exceptions import ValidationError

from hotel_booking.hotel_booking_apps.hotels.models import Room
from hotel_booking.hotel_booking_apps.users.models import BaseUser


STATUS_CHOICES = [
    ('waiting', 'Ожидание'),
    ('confirmed', 'Подтверждено'),
    ('cancelled', 'Отменено'),
    ('finished', 'Завершено'),
]
class Booking(models.Model):
    user = models.ForeignKey(BaseUser, related_name='users_booking', on_delete=models.CASCADE)
    room = models.ForeignKey(Room, related_name='rooms_booking', on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(choices=STATUS_CHOICES, max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Бронирование'
        verbose_name_plural = 'Бронирования'


    def __str__(self):
        return f"{self.user}: {self.room}"

    def clean(self):
        if self.check_in <= self.check_out:
            raise ValidationError('check_out must be after check_in')
