from rest_framework import generics, permissions, filters
from rest_framework.views import APIView
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend

from .models import Veiculo
from .services import buscar_marcas, buscar_modelos, buscar_anos
from .serializers import VeiculoSerializer

from .services import (
    buscar_marcas,
    buscar_modelos,
    buscar_anos,
    buscar_detalhes,
)


# ============================================================
# VEÍCULOS
# ============================================================

class VeiculoListCreateView(generics.ListCreateAPIView):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer
    permission_classes = [permissions.IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = [
        'status',
        'marca',
        'tipo_combustivel',
        'ano',
    ]

    search_fields = [
        'placa',
        'modelo',
        'marca',
    ]

    ordering_fields = [
        'marca',
        'modelo',
        'ano',
        'status',
    ]

    ordering = ['marca', 'modelo']

    def perform_create(self, serializer):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied(
                'Apenas administradores podem cadastrar veículos.'
            )

        serializer.save()


class VeiculoDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_update(self, serializer):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied(
                'Apenas administradores podem editar veículos.'
            )

        serializer.save()

    def perform_destroy(self, instance):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied(
                'Apenas administradores podem remover veículos.'
            )

        instance.delete()


# ============================================================
# FIPE - MARCAS
# ============================================================

class MarcaListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        marcas = buscar_marcas()
        return Response(marcas)


# ============================================================
# FIPE - MODELOS
# ============================================================

class ModeloListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, codigo_marca):
        modelos = buscar_modelos(codigo_marca)
        return Response(modelos)


# ============================================================
# FIPE - ANOS
# ============================================================

class AnoListView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, codigo_marca, codigo_modelo):
        anos = buscar_anos(codigo_marca, codigo_modelo)
        return Response(anos)

class DetalhesFipeView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, codigo_marca, codigo_modelo, codigo_ano):
        detalhes = buscar_detalhes(
            codigo_marca,
            codigo_modelo,
            codigo_ano,
        )

        return Response(detalhes)