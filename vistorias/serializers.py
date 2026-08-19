from rest_framework import serializers
from .models import Vistoria, FotoVistoria


class FotoVistoriaSerializer(serializers.ModelSerializer):
    foto_url = serializers.SerializerMethodField()

    class Meta:
        model = FotoVistoria
        fields = ['id', 'vistoria', 'foto', 'foto_url', 'descricao', 'observacao', 'upload_em']
        read_only_fields = ['id', 'upload_em']

    def get_foto_url(self, obj):
        request = self.context.get('request')
        if obj.foto and request:
            return request.build_absolute_uri(obj.foto.url)
        return None


class FotoUploadSerializer(serializers.ModelSerializer):
    """Serializer simplificado para upload de fotos."""
    class Meta:
        model = FotoVistoria
        fields = ['foto', 'descricao', 'observacao']


class VistoriaSerializer(serializers.ModelSerializer):
    fotos = FotoVistoriaSerializer(many=True, read_only=True)
    realizada_por_nome = serializers.CharField(source='realizada_por.nome', read_only=True)
    reserva_info = serializers.CharField(source='reserva.__str__', read_only=True)

    class Meta:
        model = Vistoria
        fields = [
            'id', 'reserva', 'reserva_info', 'tipo',
            'realizada_por', 'realizada_por_nome',
            'observacoes', 'fotos', 'data_hora'
        ]
        read_only_fields = ['id', 'realizada_por', 'data_hora']


class VistoriaCreateSerializer(serializers.ModelSerializer):
    """Serializer para criar vistoria com fotos."""
    class Meta:
        model = Vistoria
        fields = ['reserva', 'tipo', 'observacoes']

    def validate(self, data):
        reserva = data['reserva']
        tipo = data['tipo']

        # Verifica se a vistoria já existe para esta reserva+tipo
        if Vistoria.objects.filter(reserva=reserva, tipo=tipo).exists():
            raise serializers.ValidationError(
                f'Já existe uma vistoria de {tipo} para esta reserva.'
            )

        # Check-in só para reservas aprovadas
        if tipo == 'checkin' and reserva.status not in ['aprovada']:
            raise serializers.ValidationError(
                'Check-in só é permitido para reservas aprovadas.'
            )

        # Check-out só para reservas em andamento
        if tipo == 'checkout' and reserva.status not in ['em_andamento']:
            raise serializers.ValidationError(
                'Check-out só é permitido para reservas em andamento.'
            )

        # Verifica se o usuário tem permissão
        request = self.context.get('request')
        if request and not request.user.is_admin and reserva.usuario != request.user:
            raise serializers.ValidationError(
                'Você só pode realizar vistorias das suas próprias reservas.'
            )

        return data

    def create(self, validated_data):
        request = self.context.get('request')
        validated_data['realizada_por'] = request.user
        return super().create(validated_data)
