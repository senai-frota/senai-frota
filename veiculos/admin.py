from django.contrib import admin
from .models import Veiculo


@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'marca', 'modelo', 'ano', 'cor', 'status', 'capacidade')
    list_filter = ('status', 'marca', 'tipo_combustivel', 'ano')
    search_fields = ('placa', 'modelo', 'marca', 'renavam')
    ordering = ('marca', 'modelo')
    readonly_fields = ('criado_em', 'atualizado_em')
    fieldsets = (
        ('Informações básicas', {
            'fields': ('placa', 'marca', 'modelo', 'ano', 'cor')
        }),
        ('Especificações', {
            'fields': ('tipo_combustivel', 'capacidade', 'renavam', 'chassi')
        }),
        ('Status e mídia', {
            'fields': ('status', 'foto', 'observacoes')
        }),
        ('Metadados', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
