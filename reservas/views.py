from rest_framework import generics, permissions, status, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import Reserva
from .serializers import (
    ReservaListSerializer, ReservaCreateSerializer,
    ReservaUpdateSerializer, ReservaAprovacaoSerializer
)


class ReservaListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'veiculo']
    ordering_fields = ['data_inicio', 'criado_em']
    ordering = ['-criado_em']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return ReservaCreateSerializer
        return ReservaListSerializer

    def get_queryset(self):
        user = self.request.user
        # Admin vê todas, usuário comum vê só as suas
        if user.is_admin:
            return Reserva.objects.all()
        return Reserva.objects.filter(usuario=user)


class ReservaDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return ReservaUpdateSerializer
        return ReservaListSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Reserva.objects.all()
        return Reserva.objects.filter(usuario=user)

    def perform_update(self, serializer):
        reserva = self.get_object()
        # Só pode editar se estiver pendente
        if not reserva.pode_editar():
            raise permissions.PermissionDenied(
                'Só é possível editar reservas com status "Pendente".'
            )
        # Usuário comum só edita a própria reserva
        if not self.request.user.is_admin and reserva.usuario != self.request.user:
            raise permissions.PermissionDenied(
                'Você não tem permissão para editar esta reserva.'
            )
        serializer.save()

    def perform_destroy(self, instance):
        # Só pode cancelar/excluir se estiver pendente ou aprovada
        if not instance.pode_cancelar():
            raise permissions.PermissionDenied(
                'Só é possível cancelar reservas com status "Pendente" ou "Aprovada".'
            )
        if not self.request.user.is_admin and instance.usuario != self.request.user:
            raise permissions.PermissionDenied(
                'Você não tem permissão para cancelar esta reserva.'
            )
        # Se estava aprovada, libera o veículo
        if instance.status == 'aprovada':
            instance.veiculo.status = 'disponivel'
            instance.veiculo.save()
        instance.delete()


class ReservaAprovacaoView(generics.UpdateAPIView):
    """
    PATCH /api/reservas/<id>/aprovar/
    Apenas admin. Aprova ou nega uma reserva.
    """
    queryset = Reserva.objects.all()
    serializer_class = ReservaAprovacaoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj = super().get_object()
        # Só pode aprovar reservas pendentes
        if obj.status != 'pendente':
            raise permissions.PermissionDenied(
                'Só é possível aprovar ou negar reservas com status "Pendente".'
            )
        return obj

    def perform_update(self, serializer):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied(
                'Apenas administradores podem aprovar ou negar reservas.'
            )
        serializer.save()


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def iniciar_reserva(request, pk):
    """
    POST /api/reservas/<id>/iniciar/

    Apenas o usuário que criou a reserva pode realizar
    o check-in do veículo.
    """
    try:
        reserva = Reserva.objects.get(pk=pk)
    except Reserva.DoesNotExist:
        return Response(
            {'detail': 'Reserva não encontrada.'},
            status=status.HTTP_404_NOT_FOUND
        )

    # O check-in pertence exclusivamente ao dono da reserva.
    if reserva.usuario != request.user:
        return Response(
            {'detail': 'Apenas o solicitante da reserva pode realizar o check-in.'},
            status=status.HTTP_403_FORBIDDEN
        )

    if reserva.status != 'aprovada':
        return Response(
            {'detail': 'Só é possível iniciar reservas aprovadas.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    reserva.status = 'em_andamento'
    reserva.save()

    serializer = ReservaListSerializer(reserva)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def finalizar_reserva(request, pk):
    """
    POST /api/reservas/<id>/finalizar/

    Apenas o usuário que criou a reserva pode realizar
    o check-out do veículo.
    """
    try:
        reserva = Reserva.objects.get(pk=pk)
    except Reserva.DoesNotExist:
        return Response(
            {'detail': 'Reserva não encontrada.'},
            status=status.HTTP_404_NOT_FOUND
        )

    # O check-out pertence exclusivamente ao dono da reserva.
    if reserva.usuario != request.user:
        return Response(
            {'detail': 'Apenas o solicitante da reserva pode realizar o check-out.'},
            status=status.HTTP_403_FORBIDDEN
        )

    if reserva.status != 'em_andamento':
        return Response(
            {'detail': 'Só é possível finalizar reservas em andamento.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    reserva.status = 'concluida'
    reserva.data_devolucao_real = timezone.now()
    reserva.save()

    # Libera o veículo
    reserva.veiculo.status = 'disponivel'
    reserva.veiculo.save()

    serializer = ReservaListSerializer(reserva)
    return Response(serializer.data)