from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.authentication.api.serializers import LoginSerializer


class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer


class RefreshTokenView(TokenRefreshView):
    pass
