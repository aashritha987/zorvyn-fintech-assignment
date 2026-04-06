from rest_framework import mixins, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from apps.common.permissions import IsAdminRole, IsActiveUser
from apps.users.api.serializers import (
    CurrentUserSerializer,
    UserCreateSerializer,
    UserListSerializer,
    UserUpdateSerializer,
)
from apps.users.selectors import get_user_queryset


class UserViewSet(
    mixins.CreateModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet,
):
    queryset = get_user_queryset()
    permission_classes = (IsAuthenticated, IsActiveUser, IsAdminRole)
    search_fields = ("email", "first_name", "last_name")
    ordering_fields = ("id", "email", "first_name", "created_at")

    def get_serializer_class(self):
        if self.action == "create":
            return UserCreateSerializer
        if self.action in {"update", "partial_update"}:
            return UserUpdateSerializer
        return UserListSerializer

    @action(detail=False, methods=["get"], permission_classes=(IsAuthenticated, IsActiveUser))
    def me(self, request):
        serializer = CurrentUserSerializer(request.user)
        return Response(serializer.data)
