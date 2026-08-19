from rest_framework import serializers
from .models import Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'matricula', 'nome', 'email', 'telefone', 'setor', 'is_admin', 'is_active', 'criado_em']
        read_only_fields = ['id', 'criado_em']


class UsuarioCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = Usuario
        fields = ['matricula', 'nome', 'email', 'telefone', 'setor', 'password', 'is_admin', 'is_active']

    def create(self, validated_data):
        user = Usuario.objects.create_user(**validated_data)
        return user


class UsuarioUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['nome', 'email', 'telefone', 'setor', 'is_active']


class PerfilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id', 'matricula', 'nome', 'email', 'telefone', 'setor', 'is_admin']
