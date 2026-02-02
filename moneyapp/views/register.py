from rest_framework import generics, permissions
from django.contrib.auth.models import User
from moneyapp.serializer.serializer import UserSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]
