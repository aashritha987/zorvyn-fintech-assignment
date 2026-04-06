from rest_framework.routers import DefaultRouter

from apps.finance.api.views import FinancialRecordViewSet

router = DefaultRouter()
router.register("", FinancialRecordViewSet, basename="financial-records")

urlpatterns = router.urls
