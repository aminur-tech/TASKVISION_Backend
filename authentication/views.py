from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth.models import User

from .serializers import CustomTokenObtainPairSerializer, UserRegistrationSerializer

class LoginView(TokenObtainPairView):
    """
    POST /api/auth/login/
    Accepts 'username' (or email depending on setup) and 'password'.
    Returns JWT access + refresh tokens and user data profile summary.
    """
    permission_classes = [AllowAny]
    serializer_class = CustomTokenObtainPairSerializer


class RegisterView(generics.CreateAPIView):
    """
    POST /api/auth/register/
    Accepts creation attributes to add a new account user into the system.
    """
    queryset = User.objects.all()
    permission_classes = [AllowAny]
    serializer_class = UserRegistrationSerializer


class UserProfileView(APIView):
    """
    GET /api/auth/me/
    Requires valid Bearer Token in authorization header. Returns current active session metadata.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        return Response({
            'id': user.id,
            'username': user.username,
            'email': user.email
        }, status=status.HTTP_200_OK)