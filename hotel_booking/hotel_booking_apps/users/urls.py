from django.urls import path


from .views import UserDetailApi, UserCreateApi

app_name = 'users'

urlpatterns =[
    path('me/', UserDetailApi.as_view(), name='me_detail'),
    path('register/', UserCreateApi.as_view(), name='user_register'),
]