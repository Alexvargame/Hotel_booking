from django.shortcuts import render, get_object_or_404
from django.http import Http404
from django.utils import timezone
from dateutil.relativedelta import relativedelta
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from django.db.models import Avg
from rest_framework.pagination import PageNumberPagination


from rest_framework.permissions import IsAuthenticated

from .models import Hotel, Room
from .serializers import HotelSerializer, RoomSerializer

class HotelsViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request):

        hotels = Hotel.objects.annotate(avg_rating=Avg('reviews__rating'))

        # Поиск по названию
        search = request.GET.get('search')
        if search:
            hotels = hotels.filter(name__icontains=search)

        # Фильтр по рейтингу (целое число из отеля)
        rating = request.GET.get('rating')
        if rating:
            hotels = hotels.filter(rating=rating)

        # Пагинация
        paginator = PageNumberPagination()
        paginator.page_size = 10
        result_page = paginator.paginate_queryset(hotels, request)
        serializer = HotelSerializer(hotels, many=True)

        return paginator.get_paginated_response(serializer.data)


class HotelDetailViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request, pk):
        hotel = get_object_or_404(Hotel, id=pk)
        free_rooms = hotel.rooms.filter(is_available=True)
        serializer = HotelSerializer(hotel, context={'request': request})
        return Response(serializer.data)

class RoomsViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request):
        rooms = Room.objects.filter(is_available=True)
        search = request.GET.get('search')
        if search:
            rooms = rooms.filter(number__icontains=search)

        # Фильтр по рейтингу (целое число из отеля)
        room_type_id = request.GET.get('room_type_id')
        if room_type_id:
            rooms = rooms.filter(room_type_id=room_type_id)

        capacity = request.GET.get('capacity')
        if capacity:
            rooms = rooms.filter(room_type__capacity=capacity)

        serializer = RoomSerializer(rooms, many=True)

        return Response(serializer.data)



