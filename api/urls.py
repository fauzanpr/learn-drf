from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView

urlpatterns = [
    # auth
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("", include("users.urls")),
    
    path("", include("finance.urls")),
    path("", include('category.urls')),
    path("", include('tag.urls'))
]
