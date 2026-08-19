from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Vistoria, FotoVistoria
from .serializers import (
    VistoriaSerializer, VistoriaCreateSerializer,
    FotoVistoriaSerializer, FotoUploadSerializer
)


class VistoriaListCreateView(generics.ListCreateAPIView):
    queryset = Vistoria.objects.all()
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['reserva', 'tipo']

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return VistoriaCreateSerializer
        return VistoriaSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Vistoria.objects.all()
        # Usuário comum vê só as vistorias das próprias reservas
        return Vistoria.objects.filter(reserva__usuario=user)


class VistoriaDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Vistoria.objects.all()
    serializer_class = VistoriaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Vistoria.objects.all()
        return Vistoria.objects.filter(reserva__usuario=user)

    def perform_destroy(self, instance):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied(
                'Apenas administradores podem remover vistorias.'
            )
        instance.delete()


class FotoVistoriaListCreateView(generics.ListCreateAPIView):
    queryset = FotoVistoria.objects.all()
    serializer_class = FotoVistoriaSerializer
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return FotoVistoria.objects.all()
        return FotoVistoria.objects.filter(vistoria__reserva__usuario=user)

    def perform_create(self, serializer):
        vistoria_id = self.request.data.get('vistoria')
        try:
            vistoria = Vistoria.objects.get(pk=vistoria_id)
        except Vistoria.DoesNotExist:
            raise permissions.PermissionDenied('Vistoria não encontrada.')

        # Verifica permissão
        if not self.request.user.is_admin and vistoria.reserva.usuario != self.request.user:
            raise permissions.PermissionDenied(
                'Você só pode adicionar fotos às suas próprias vistorias.'
            )

        serializer.save(vistoria=vistoria)


class FotoVistoriaDetailView(generics.RetrieveDestroyAPIView):
    queryset = FotoVistoria.objects.all()
    serializer_class = FotoVistoriaSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return FotoVistoria.objects.all()
        return FotoVistoria.objects.filter(vistoria__reserva__usuario=user)

    def perform_destroy(self, instance):
        if not self.request.user.is_admin:
            raise permissions.PermissionDenied(
                'Apenas administradores podem remover fotos.'
            )
        instance.delete()


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def upload_multiplas_fotos(request, vistoria_id):
    """
    POST /api/vistorias/<vistoria_id>/upload-fotos/
    Upload de múltiplas fotos de uma vez para uma vistoria.
    Body: multipart/form-data
      - fotos[]: arquivos de imagem
      - descricoes[]: descrições correspondentes (opcional)
      - observacoes[]: observações correspondentes (opcional)
    """
    try:
        vistoria = Vistoria.objects.get(pk=vistoria_id)
    except Vistoria.DoesNotExist:
        return Response({'detail': 'Vistoria não encontrada.'}, status=status.HTTP_404_NOT_FOUND)

    # Permissão
    if not request.user.is_admin and vistoria.reserva.usuario != request.user:
        return Response({'detail': 'Sem permissão.'}, status=status.HTTP_403_FORBIDDEN)

    fotos = request.FILES.getlist('fotos')
    if not fotos:
        return Response({'detail': 'Nenhuma foto enviada.'}, status=status.HTTP_400_BAD_REQUEST)

    # Limita a 5 fotos por vistoria (regra de negócio)
    fotos_existentes = vistoria.fotos.count()
    if fotos_existentes + len(fotos) > 5:
        return Response(
            {'detail': f'Limite de 5 fotos por vistoria. Já existem {fotos_existentes} fotos.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    descricoes = request.data.getlist('descricoes', [])
    observacoes = request.data.getlist('observacoes', [])

    criadas = []
    for i, foto in enumerate(fotos):
        descricao = descricoes[i] if i < len(descricoes) else None
        observacao = observacoes[i] if i < len(observacoes) else None

        foto_obj = FotoVistoria.objects.create(
            vistoria=vistoria,
            foto=foto,
            descricao=descricao,
            observacao=observacao
        )
        criadas.append(foto_obj)

    serializer = FotoVistoriaSerializer(criadas, many=True, context={'request': request})
    return Response(serializer.data, status=status.HTTP_201_CREATED)
