from django.contrib import admin

from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'room', 'check_in',
                    'check_out', 'total_price', 'status',
                    'created_at', 'updated_at')

