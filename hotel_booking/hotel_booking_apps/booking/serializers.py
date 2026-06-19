from rest_framework import serializers

from .models import Booking
from hotel_booking.hotel_booking_apps.hotels.models import Room

class BookingSerializer(serializers.ModelSerializer):
    # total_price = serializers.SerializerMethodField()
    room_id = serializers.IntegerField(write_only=True)
    class Meta:
        model = Booking
        fields = '__all__'
        read_only_fields = ('user', 'room', 'status', 'total_price')

        # def get_total_price(self, obj):
        #     return (obj.check_out-obj.check_in).days * obj.room.room_type.price_per_night

    def validate(self, data):
        room_id = data.get('room_id')
        check_in = data.get('check_in')
        check_out = data.get('check_out')

        room = Room.objects.get(id=room_id)

        if Booking.objects.filter(
                room=room,
                status__in=['waiting', 'confirmed'],
                check_in__lt=check_out,
                check_out__gt=check_in
        ).exists():
            raise serializers.ValidationError("Room already booked")

        nights = (check_out - check_in).days
        data['total_price'] = nights * room.room_type.price_per_night
        data['room'] = room
        return data

    def create(self, validated_data):
        validated_data.pop('room_id')
        return Booking.objects.create(**validated_data)





