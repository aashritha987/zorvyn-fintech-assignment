from apps.users.models import User


def get_user_queryset():
    return User.objects.all().order_by("id")
