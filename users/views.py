from django.shortcuts import render
from .models import *
from rest_framework import generics
from .serializers import *
from django.contrib.auth import get_user_model
from .jwt_serializers import CustomTokenObtainPairSerializer


# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .serializers import RegisterSerializer

# # Create your views here.

user = get_user_model()

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    queryset = User.objects.all()

class CustomTokenObtainPairView(generics.GenericAPIView):
    serializer_class = CustomTokenObtainPairSerializer