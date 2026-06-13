from django.contrib import admin

from .models import Hotel, RoomType, Room

@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'address', 'rating', 'created_at', 'updated_at')

@admin.register(RoomType)
class RoomTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'capacity', 'price_per_night')

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('id', 'hotel', 'room_type', 'number', 'floor', 'is_available')