from django.urls import path

from .views import (HotelsViewApi, HotelDetailViewApi,
                    RoomsViewApi, RoomAvailableDateViewApi,
                    HotelReviewCreateViewApi, HotelReviewsViewApi)
app_name = 'hotels'
urlpatterns =[
    path('hotels/', HotelsViewApi.as_view(), name='hotels_list'),
    path('hotels/<int:pk>/', HotelDetailViewApi.as_view(), name='hotel_detail'),
    path('rooms/', RoomsViewApi.as_view(), name='rooms_list'),
    path('available/', RoomAvailableDateViewApi.as_view(), name='rooms_available'),
    path('hotels/<int:pk>/review/', HotelReviewCreateViewApi.as_view(), name='hotel_review_create'),
    path('hotels/<int:pk>/reviews/', HotelReviewsViewApi.as_view(), name='hotel_reviews')


]