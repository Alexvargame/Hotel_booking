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

from .models import Hotel, Room, RoomType
from .serializers import HotelSerializer, RoomSerializer

from hotel_booking.hotel_booking_apps.booking.models import Booking
from hotel_booking.hotel_booking_apps.review.serializers import ReviewSerializer
from hotel_booking.hotel_booking_apps.review.models import Review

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

class RoomAvailableDateViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def post(self, request):
        check_in = request.data.get('check_in')
        check_out = request.data.get('check_out')
        guests = request.data.get('guests')

        hotels = Hotel.objects.all()
        ROOMS = []
        for hotel in hotels:
            temp = {hotel.name: {}}
            rooms = Room.objects.filter(
                is_available=True,
                room_type__capacity__gte=guests,  # фильтр по вместимости через тип
                hotel_id=hotel.id,
            )
            rooms = rooms.exclude(
                rooms_booking__status__in=['waiting', 'confirmed'],
                rooms_booking__check_in__lt=check_out,
                rooms_booking__check_out__gt=check_in
            )
            serialeizer = RoomSerializer(rooms, many=True)
            temp[hotel.name] = serialeizer.data
            ROOMS.append(temp)

        return Response(ROOMS)

class HotelReviewCreateViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        comment = request.data.get('comment')
        rating = request.data.get('rating')
        hotel = get_object_or_404(Hotel, id=pk)
        if Review.objects.filter(user=request.user, hotel=hotel).exists():
            return Response({"error": "You have already reviewed this hotel"}, status=400)

        booking = Booking.objects.filter(user=request.user,room__hotel=hotel, status='finished').first()
        if not booking:
            return Response({"error": "You need a finished booking in this hotel"}, status=403)

        review = Review.objects.create(
            user=request.user,
            hotel=hotel,
            comment=comment,
            rating=rating,
        )
        serializer = ReviewSerializer(review)
        return Response(serializer.data, status=201)


class HotelReviewsViewApi(APIView):
    permission_classes = []
    authentication_classes = []

    def get(self, request, pk):
        hotel = get_object_or_404(Hotel, id=pk)
        reviews = Review.objects.filter(hotel=hotel)

        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data)

