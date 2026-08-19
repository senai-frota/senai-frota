from rest_framework import serializers
from django.utils import timezone
from .models import Reserva
from veiculos.models import Veiculo


class ReservaListSerializer(serializers.ModelSerializer):
    usuario_nome = serializers.CharField(source='usuario.nome', read_only=True)
    usuario_matricula = serializers.CharField(source='usuario.matricula', read_only=True)
    veiculo_info = serializers.CharField(source='veiculo.__str__', read_only=True)
    veiculo_placa = serializers.CharField(source='veiculo.placa', read_only=True)
    admin_aprovador_nome = serializers.CharField(source='admin_aprovador.nome', read_only=True)

    class Meta:
        model = Reserva
        fields = [
            'id', 'usuario', 'usuario_nome', 'usuario_matricula',
            'veiculo', 'veiculo_info', 'veiculo_placa',
            'data_inicio', 'data_fim', 'data_devolucao_real',
            'motivo', 'destino', 'passageiros',
            'status', 'admin_aprovador', 'admin_aprovador_nome',
            'data_aprovacao', 'observacao_admin',
            'criado_em', 'atualizado_em'
        ]
        read_only_fields = [
            'id', 'usuario', 'status', 'admin_aprovador',
            'data_aprovacao', 'criado_em', 'atualizado_em'
        ]


class ReservaCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = [
            'veiculo', 'data_inicio', 'data_fim',
            'motivo', 'destino', 'passageiros'
        ]

    def validate(self, data):
        # Validação: data_inicio deve ser anterior a data_fim
        if data['data_inicio'] >= data['data_fim']:
            raise serializers.ValidationError(
                'A data de retirada deve ser anterior à data de devolução.'
            )

        # Validação: data_inicio não pode ser no passado
        if data['data_inicio'] < timezone.now():
            raise serializers.ValidationError(
                'A data de retirada não pode ser no passado.'
            )

        # Validação: veículo deve estar disponível
        veiculo = data['veiculo']
        if veiculo.status != 'disponivel':
            raise serializers.ValidationError(
                f'O veículo {veiculo} não está disponível no momento (status: {veiculo.get_status_display()}).'
            )

        # Validação: não pode haver reserva conflitante no mesmo período
        conflitos = Reserva.objects.filter(
            veiculo=veiculo,
            status__in=['pendente', 'aprovada', 'em_andamento'],
            data_inicio__lt=data['data_fim'],
            data_fim__gt=data['data_inicio']
        )
        if self.instance:
            conflitos = conflitos.exclude(pk=self.instance.pk)

        if conflitos.exists():
            raise serializers.ValidationError(
                'Este veículo já possui uma reserva no período solicitado.'
            )

        return data

    def create(self, validated_data):
        validated_data['usuario'] = self.context['request'].user
        return super().create(validated_data)


class ReservaUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = ['data_inicio', 'data_fim', 'motivo', 'destino', 'passageiros']

    def validate(self, data):
        instance = self.instance
        data_inicio = data.get('data_inicio', instance.data_inicio)
        data_fim = data.get('data_fim', instance.data_fim)

        if data_inicio >= data_fim:
            raise serializers.ValidationError(
                'A data de retirada deve ser anterior à data de devolução.'
            )

        if data_inicio < timezone.now():
            raise serializers.ValidationError(
                'A data de retirada não pode ser no passado.'
            )

        return data


class ReservaAprovacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = ['status', 'observacao_admin']
        extra_kwargs = {
            'status': {'required': True},
        }

    def validate_status(self, value):
        if value not in ['aprovada', 'negada']:
            raise serializers.ValidationError(
                'O status deve ser "aprovada" ou "negada".'
            )
        return value

    def update(self, instance, validated_data):
        from django.utils import timezone
        instance.status = validated_data.get('status', instance.status)
        instance.observacao_admin = validated_data.get('observacao_admin', instance.observacao_admin)
        instance.admin_aprovador = self.context['request'].user
        instance.data_aprovacao = timezone.now()
        instance.save()

        # Atualiza status do veículo se aprovada
        if instance.status == 'aprovada':
            instance.veiculo.status = 'em_uso'
            instance.veiculo.save()

        return instance
