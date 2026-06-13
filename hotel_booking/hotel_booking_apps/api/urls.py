

from django.urls import path, include

urlpatterns = [

    path('users/', include(('hotel_booking.hotel_booking_apps.users.urls', 'users'), namespace='users')),
    path('hotels/', include(('hotel_booking.hotel_booking_apps.hotels.urls', 'hotels'), namespace='hotels')),
    path('booking/', include(('hotel_booking.hotel_booking_apps.booking.urls', 'booking'), namespace='booking')),
    path('review/', include(('hotel_booking.hotel_booking_apps.review.urls', 'review'), namespace='review')),

]
