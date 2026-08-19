from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from .serializers import (
    UsuarioSerializer, UsuarioCreateSerializer,
    UsuarioUpdateSerializer, PerfilSerializer
)

Usuario = get_user_model()


class CustomTokenObtainPairView(TokenObtainPairView):
    """
    POST /api/usuarios/login/
    Recebe matricula e password, retorna access + refresh tokens.
    """
    pass


class PerfilView(APIView):
    """
    GET /api/usuarios/perfil/
    Retorna os dados do usuário autenticado.
    """
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = PerfilSerializer(request.user)
        return Response(serializer.data)


class UsuarioListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/usuarios/        -> Lista usuários (admin)
    POST /api/usuarios/        -> Cria usuário (admin)
    """
    queryset = Usuario.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return UsuarioCreateSerializer
        return UsuarioSerializer

    def get_queryset(self):
        queryset = Usuario.objects.all()
        # Filtros opcionais
        ativo = self.request.query_params.get('ativo')
        setor = self.request.query_params.get('setor')
        if ativo is not None:
            queryset = queryset.filter(is_active=ativo.lower() == 'true')
        if setor:
            queryset = queryset.filter(setor__icontains=setor)
        return queryset

    def perform_create(self, serializer):
        # Apenas admin pode criar usuários
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied('Apenas administradores podem criar usuários.')
        serializer.save()


class UsuarioDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/usuarios/<id>/  -> Detalhes do usuário
    PATCH  /api/usuarios/<id>/  -> Atualiza usuário
    DELETE /api/usuarios/<id>/  -> Remove usuário
    """
    queryset = Usuario.objects.all()
    serializer_class = UsuarioUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj = super().get_object()
        # Usuário comum só pode ver/editar a si mesmo
        if not self.request.user.is_admin and obj.id != self.request.user.id:
            raise permissions.PermissionDenied('Você não tem permissão para acessar este usuário.')
        return obj

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return UsuarioSerializer
        return UsuarioUpdateSerializer

    def perform_destroy(self, instance):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied('Apenas administradores podem remover usuários.')
        instance.delete()


