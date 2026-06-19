from django.shortcuts import render, get_object_or_404
from django.http import Http404
from django.utils import timezone
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from django.core.exceptions import ValidationError



from rest_framework.permissions import IsAuthenticated

from .models import Booking
from .serializers import BookingSerializer
from .tasks import simulate_card_payment
# from hotel_booking.hotel_booking_apps.users.models import BaseUser
from hotel_booking.hotel_booking_apps.hotels.models import Room


class BookingCreateViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        # user = request.user
        # room_id = request.data.get('room_id')
        # check_in = request.data.get('check_in')
        # check_out = request.data.get('check_out')
        #
        # room = Room.objects.get(id=room_id)
        #
        # existing_booking = Booking.objects.filter(
        #     room=room,
        #     status__in=['waiting', 'confirmed'],
        #     check_in__lt=check_out,
        #     check_out__gt=check_in
        # ).exists()
        #
        # if existing_booking:
        #     raise ValidationError("Room is already booked for these dates")
        # check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
        # check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
        #
        # total_price = (check_out_date - check_in_date).days * room.room_type.price_per_night
        # booking = Booking.objects.create(
        #     user=request.user,
        #     room=room,
        #     status='waiting',
        #     check_in=check_in,
        #     check_out=check_out,
        #     total_price=total_price,
        # )
        # serializer = BookingSerializer(booking)

        serializer = BookingSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(serializer.data, status=201)

class BookingsViewApi(APIView):

    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        bookings = Booking.objects.filter(user=request.user)
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)


class BookingDetailViewApi(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        booking = get_object_or_404(Booking, id=pk)
        if booking.user == request.user:
            serializer = BookingSerializer(booking)
            return Response(serializer.data)
        raise ValidationError("This booking is not yours")

class BookingCancelViewApi(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
       # cancel_booking_id = request.data.get('booking_id')
        cancel_booking = get_object_or_404(Booking, id=pk)#cancel_booking_id)
        if cancel_booking.user == request.user or cancel_booking.check_in > datetime.today().date():
            room = get_object_or_404(Room, id=cancel_booking.room.id)
            if room:
                room.is_available = True
                room.save()
            cancel_booking.status = "cancelled"
            cancel_booking.save()
            return Response(status=201)

class BookingPurchaseViewApi(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):

        booking = get_object_or_404(Booking, id=pk)
        print(booking.user, booking.status)
        if booking.user == request.user and booking.status == 'waiting':
            task = simulate_card_payment.delay(request.user.id, booking.id)
            return Response(
                {
                    'task_id': task.id,
                    'status': "Payment processinng",
                },
                status=202
            )
        return  Response({"error": "Invalid paymennt method"}, status=400)

