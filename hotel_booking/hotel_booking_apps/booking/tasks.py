from celery import shared_task
from django.utils import timezone
from datetime import datetime, date, timedelta
from hotel_booking.hotel_booking_apps.users.models import BaseUser
from hotel_booking.hotel_booking_apps.booking.models import Booking
import random
import time

@shared_task
def simulate_card_payment(user_id, booking_id):
    time.sleep(random.randint(5, 10))

    if random.random() > 0.95:
        raise Exception("Payment failed")

    user = BaseUser.objects.get(id=user_id)
    booking = Booking.objects.get(id=booking_id)
    booking.status = "confirmed"
    booking.save()

    return {"status": "success", "booking_id": booking.id}

@shared_task
def deactivate_expired_bookings():
    bookings = Booking.objects.filter(status='confirmed', check_out__lt=date.today())

    count = bookings.count()
    bookings.update(status='finished')
    return f"Updated {count} bookings to finished"

@shared_task
def send_reminder():
    check_in = date.today() + timedelta(days=1)
    bookings = Booking.objects.filter(status='confirmed', check_in=check_in)
    count = bookings.count()
    for book in bookings:
        print(book)
    return f"Sended {count} reminders"