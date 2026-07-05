from rest_framework import serializers
from django.contrib.auth.models import User
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Customizes the JWT response payload to return user details 
    along with the access and refresh tokens.
    """
    def validate(self, attrs):
        # Base validation handles password checking and returns standard 'access' and 'refresh' keys
        data = super().validate(attrs)
        
        # Inject user data into the response JSON payload for Next.js global state (e.g., Zustand)
        data['user'] = {
            'id': self.user.id,
            'username': self.user.username,
            'email': self.user.email,
        }
        return data


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Handles secure new user sign-ups with password hashing.
    """
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']

    def create(self, validated_data):
        # Use create_user to automatically handle underlying password hashing securely!
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user