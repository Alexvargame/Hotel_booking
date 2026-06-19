from django.urls import path

from .views import BookingCreateViewApi, BookingsViewApi, BookingCancelViewApi, BookingDetailViewApi, BookingPurchaseViewApi

app_name = 'bookings'
urlpatterns =[
    path('create/', BookingCreateViewApi.as_view(), name='booking_create'),
    path('bookings/', BookingsViewApi.as_view(), name='bookings'),
    path('bookings/<int:pk>/', BookingDetailViewApi.as_view(), name='booking_detail'),
    path('bookings/<int:pk>/cancel/', BookingCancelViewApi.as_view(), name='booking_cancel'),
    path('bookings/<int:pk>/pay/', BookingPurchaseViewApi.as_view(), name='booking_pay'),
]