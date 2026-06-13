from rest_framework import serializers

from .models import Hotel, Room


class HotelSerializer(serializers.ModelSerializer):
    avg_rating = serializers.FloatField(read_only=True)
    rooms = serializers.SerializerMethodField()


    class Meta:
        model = Hotel
        fields = ('name', 'description', 'address', 'rating',
                  'created_at', 'updated_at', 'avg_rating', 'rooms')

    def get_rooms(self, obj):
        request = self.context.get('request')
        if request:
            rooms = obj.rooms.filter(is_available=True)
            if rooms:
                return RoomSerializer(rooms, many=True, context={'request': request}).data

class RoomSerializer(serializers.ModelSerializer):

    class Meta:
        model = Room
        fields = ('hotel', 'room_type', 'number', 'floor')