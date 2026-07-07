from django.contrib.auth.models import User
from django.db import OperationalError
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.exceptions import ValidationError

from .serializers import CustomTokenObtainPairSerializer, UserRegistrationSerializer


class LoginView(TokenObtainPairView):
    """
    POST /api/auth/login/
    Accepts 'username' (or email depending on setup) and 'password'.
    Returns JWT access + refresh tokens and user data profile summary.
    """
    permission_classes = [AllowAny]
    serializer_class = CustomTokenObtainPairSerializer

    def post(self, request, *args, **kwargs):
        try:
            return super().post(request, *args, **kwargs)
        except OperationalError:
            return Response(
                {'detail': 'Authentication service is temporarily unavailable. Please try again shortly.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )
        except ValidationError as exc:
            return Response({'detail': exc.detail if isinstance(exc.detail, str) else 'Invalid username or password.'}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as exc:
            return Response({'detail': str(exc) or 'Authentication failed.'}, status=status.HTTP_400_BAD_REQUEST)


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