from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import LoginView, RegisterView, UserProfileView

urlpatterns = [
    # Main authentication pipelines
    path('register/', RegisterView.as_view(), name='auth_register'),
    path('login/', LoginView.as_view(), name='auth_login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Utility profile checker
    path('me/', UserProfileView.as_view(), name='auth_me'),
]