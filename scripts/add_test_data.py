import os
import django
from datetime import datetime
import sys
sys.path.insert(0, r'C:\Python311\django\hotel_booking')

# Настройка Django окружения
os.environ.setdefault('DJANGO_SETTINGS_MODULE', "hotel_booking.config.django.base")

django.setup()

from hotel_booking.hotel_booking_apps.users.models import BaseUser
from hotel_booking.hotel_booking_apps.hotels.models import (
    Hotel, RoomType, Room, RoomTypePhoto
)
now = datetime.now()

def add_test_data():
    print("Заполнение тестовыми данными...")

    # --- Отели ---
    hotel1, _ = Hotel.objects.get_or_create(
        name="Grand Plaza Munich",
        defaults={
            "description": "Роскошный отель в центре Мюнхена. Wi-Fi, спа, ресторан.",
            "address": "Marienplatz 1, 80331 München",
            "rating": 5,
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
    )

    hotel2, _ = Hotel.objects.get_or_create(
        name="Budget Inn Munich",
        defaults={
            "description": "Недорогой отель рядом с вокзалом.",
            "address": "Bahnhofstr. 10, 80335 München",
            "rating": 3,
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
    )

    # --- Типы номеров ---
    standard, _ = RoomType.objects.get_or_create(
        name="Standard",
        defaults={
            "description": "Обычный номер с кроватью и ванной",
            "capacity": 2,
            "price_per_night": 80.00
        }
    )

    lux, _ = RoomType.objects.get_or_create(
        name="Lux",
        defaults={
            "description": "Большой номер с видом на город",
            "capacity": 4,
            "price_per_night": 150.00
        }
    )

    # --- Фото типов номеров (необязательно) ---
    RoomTypePhoto.objects.get_or_create(
        room_type=standard,
        url="https://example.com/standard.jpg",
        order=1
    )
    RoomTypePhoto.objects.get_or_create(
        room_type=lux,
        url="https://example.com/lux.jpg",
        order=1
    )

    # --- Номера ---
    for i in range(1, 6):  # 5 номеров стандарт
        Room.objects.get_or_create(
            hotel=hotel1,
            room_type=standard,
            number=f"10{i}",
            floor="1",
            is_available=True
        )

    for i in range(1, 4):  # 3 номера люкс
        Room.objects.get_or_create(
            hotel=hotel1,
            room_type=lux,
            number=f"20{i}",
            floor="2",
            is_available=True
        )

    # Номера во втором отеле (только стандарт)
    for i in range(1, 4):
        Room.objects.get_or_create(
            hotel=hotel2,
            room_type=standard,
            number=f"10{i}",
            floor="1",
            is_available=True
        )

    # --- Тестовый пользователь ---
    user, created = BaseUser.objects.get_or_create(
        email="test@test.com",
        defaults={
            "username": "testuser",
            "phone": "123456789",
            "bonus_balance": 100.00,
            "is_active": True
        }
    )
    if created:
        user.set_password("test123")
        user.save()

    print(f"✅ Добавлено: {Hotel.objects.count()} отелей, {RoomType.objects.count()} типов, {Room.objects.count()} номеров")
    print(f"✅ Пользователь: test@test.com / test123")

if __name__ == "__main__":
    add_test_data()