from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    CustomTokenObtainPairView, PerfilView,
    UsuarioListCreateView, UsuarioDetailView
)

urlpatterns = [
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('perfil/', PerfilView.as_view(), name='perfil'),
    path('', UsuarioListCreateView.as_view(), name='usuario-list-create'),
    path('<int:pk>/', UsuarioDetailView.as_view(), name='usuario-detail'),
]
