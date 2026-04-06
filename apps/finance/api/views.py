from rest_framework import status, viewsets
from rest_framework.response import Response

from apps.finance.api.serializers import FinancialRecordSerializer
from apps.finance.filters import FinancialRecordFilter
from apps.finance.permissions import FinancialRecordPermission
from apps.finance.selectors import get_financial_record_queryset
from apps.finance.services import soft_delete_financial_record


class FinancialRecordViewSet(viewsets.ModelViewSet):
    serializer_class = FinancialRecordSerializer
    queryset = get_financial_record_queryset()
    filterset_class = FinancialRecordFilter
    search_fields = ("category", "description")
    ordering_fields = ("transaction_date", "amount", "created_at")
    permission_classes = (FinancialRecordPermission,)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        soft_delete_financial_record(instance=instance, actor=request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
