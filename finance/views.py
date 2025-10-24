from rest_framework.viewsets import ModelViewSet
from .models import Finance
from .serializers import FinanceSerializer

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.permissions import IsAuthenticated

class FinanceViewSet(ModelViewSet):
    queryset = Finance.objects.all()
    serializer_class = FinanceSerializer
    permission_classes = [IsAuthenticated]
    
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    filterset_fields = ["tags"]
    
    search_fields = ["name"]
    
    ordering_fields = ["id", "name", "amount"]