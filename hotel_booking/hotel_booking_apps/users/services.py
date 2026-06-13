from django.db import transaction
from django.utils import timezone

from hotel_booking.hotel_booking_apps.users.models import BaseUser


@transaction.atomic
def user_create(*, email, username, name=None, surname=None, phone=None, is_active=True, is_admin=False,
                password=None, bonus_balance=0):
    print(email, username, name, surname, phone, is_active, is_admin, user_role)
    user = BaseUser.objects.create_user(email=email, username=username, name=name, surname=surname,
                                        phone=phone, is_active=is_active, bonus_balance=bonus_balance, password=password)
    return user
