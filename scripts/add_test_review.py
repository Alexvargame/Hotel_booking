import os
import sys
import django
from datetime import datetime, timedelta

sys.path.insert(0, r'C:\Python311\django\hotel_booking')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_booking.config.django.base')
django.setup()

from hotel_booking.hotel_booking_apps.users.models import BaseUser
from hotel_booking.hotel_booking_apps.hotels.models import Hotel
from hotel_booking.hotel_booking_apps.review.models import Review


def create_reviews():
    user = BaseUser.objects.first()
    if not user:
        print("Нет пользователей.")
        return

    hotels = Hotel.objects.all()
    if hotels.count() < 2:
        print("Нужно минимум 2 отеля.")
        return

    hotel1 = hotels[0]
    Review.objects.get_or_create(
        user=user,
        hotel=hotel1,
        defaults={
            "rating": 5,
            "comment": "Отличный отель! Чисто, уютно.",
            "created_at": datetime.now() - timedelta(days=5)
        }
    )
    Review.objects.get_or_create(
        user=user,
        hotel=hotel1,
        defaults={
            "rating": 4,
            "comment": "Хороший отель, но шумновато.",
            "created_at": datetime.now() - timedelta(days=10)
        }
    )

    hotel2 = hotels[1]
    Review.objects.get_or_create(
        user=user,
        hotel=hotel2,
        defaults={
            "rating": 3,
            "comment": "Неплохо за свои деньги.",
            "created_at": datetime.now() - timedelta(days=3)
        }
    )

    print(f"✅ Добавлено отзывов: {Review.objects.count()}")


if __name__ == "__main__":
    create_reviews()