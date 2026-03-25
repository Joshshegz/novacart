from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth import authenticate

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
   def validate(self, attrs):
       email =  attrs.get("email")
       password = attrs.get("password")

       user = authenticate(email=email, password=password)

       if user is None:
           raise Exception("your password and email are invalid")
       
       data = super().validate(attrs)

       data["username"] = user.username
       data["email"] = user.email

       return data
