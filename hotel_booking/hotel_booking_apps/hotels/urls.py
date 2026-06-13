from django.urls import path

from .views import HotelsViewApi, HotelDetailViewApi, RoomsViewApi
app_name = 'hotels'
urlpatterns =[
    path('hotels/', HotelsViewApi.as_view(), name='hotels_list'),
    path('hotels/<int:pk>/', HotelDetailViewApi.as_view(), name='hotel_detail'),
    path('rooms/', RoomsViewApi.as_view(), name='rooms_list'),

]