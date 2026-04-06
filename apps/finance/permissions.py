from rest_framework.permissions import BasePermission, SAFE_METHODS


class FinancialRecordPermission(BasePermission):
    message = "You do not have permission to perform this action on financial records."

    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated or not user.is_active:
            return False
        if request.method in SAFE_METHODS:
            return True
        return user.role == user.Role.ADMIN
