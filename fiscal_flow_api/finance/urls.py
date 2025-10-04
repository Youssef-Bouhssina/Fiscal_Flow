# finance/urls.py (Create this new file)

from django.urls import path, include
from rest_framework.routers import DefaultRouter

# Import your viewsets here later
# from .views import TransactionViewSet, CategoryViewSet, SummaryReportView 

router = DefaultRouter()
# router.register('transactions', TransactionViewSet)
# router.register('categories', CategoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
    # path('reports/summary/', SummaryReportView.as_view(), name='summary-report'),
]
