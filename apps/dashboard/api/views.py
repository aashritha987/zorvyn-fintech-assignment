from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.common.permissions import IsActiveUser
from apps.dashboard.api.serializers import DashboardQuerySerializer
from apps.dashboard.selectors import build_dashboard_summary


class DashboardSummaryView(APIView):
    permission_classes = (IsAuthenticated, IsActiveUser)

    def get(self, request):
        serializer = DashboardQuerySerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)
        return Response(build_dashboard_summary(**serializer.validated_data))
