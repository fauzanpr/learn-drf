from rest_framework.routers import DefaultRouter
from .views import FinanceViewSet

routers = DefaultRouter()
routers.register(r"finances", viewset=FinanceViewSet, basename="finance")

urlpatterns = routers.urls
