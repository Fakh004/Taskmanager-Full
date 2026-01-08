from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth import authenticate, login, logout
from .serializers import *
from .models import *

class RegisterAPIView(generics.ListCreateAPIView):
    serializer_class = RegisterSerializer
    queryset = User.objects.all()
    permission_classes = [AllowAny]

@api_view(['POST'])
@permission_classes([AllowAny])  
def login_api_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response(
            {"error_message": "Fields are required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return Response(
            {"message": "Login successful"},
            status=status.HTTP_200_OK
        )
    return Response(
        {"error_message": "Invalid credentials"},
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_api_view(request):
    logout(request)
    return Response({'message':'Logout successful!'}, status=status.HTTP_200_OK)
