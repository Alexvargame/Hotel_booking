from django.shortcuts import render
from django.http import Http404
from django.utils import timezone
from dateutil.relativedelta import relativedelta
from rest_framework.views import APIView
from rest_framework import status

from rest_framework.permissions import IsAuthenticated
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

from rest_framework.response import Response

from .serializers import UserInputSerializer, UserOutputSerializer

class UserDetailApi( APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user is None:
            raise Http404
        serializer = UserOutputSerializer(request.user)
        return Response(serializer.data)


@method_decorator(csrf_exempt, name='dispatch')
class UserCreateApi(APIView):
    permission_classes = []
    authentication_classes = []

    def post(self, request):
        print("POST")
        serializer = UserInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(status=201)
