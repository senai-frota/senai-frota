from django.contrib import admin
from .models import Reserva


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'usuario', 'veiculo', 'data_inicio',
        'data_fim', 'status', 'admin_aprovador', 'criado_em'
    )
    list_filter = ('status', 'data_inicio', 'criado_em')
    search_fields = ('usuario__nome', 'usuario__matricula', 'veiculo__placa', 'motivo')
    ordering = ('-criado_em',)
    readonly_fields = ('criado_em', 'atualizado_em', 'data_aprovacao')
    date_hierarchy = 'data_inicio'

    fieldsets = (
        ('Solicitação', {
            'fields': ('usuario', 'veiculo', 'motivo', 'destino', 'passageiros')
        }),
        ('Datas', {
            'fields': ('data_inicio', 'data_fim', 'data_devolucao_real')
        }),
        ('Aprovação', {
            'fields': ('status', 'admin_aprovador', 'data_aprovacao', 'observacao_admin')
        }),
        ('Metadados', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
