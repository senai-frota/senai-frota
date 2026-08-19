from django.db import models
from django.conf import settings
from veiculos.models import Veiculo


class Reserva(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('aprovada', 'Aprovada'),
        ('negada', 'Negada'),
        ('em_andamento', 'Em andamento'),
        ('concluida', 'Concluída'),
        ('cancelada', 'Cancelada'),
    ]

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reservas',
        verbose_name='Solicitante'
    )
    veiculo = models.ForeignKey(
        Veiculo,
        on_delete=models.CASCADE,
        related_name='reservas',
        verbose_name='Veículo'
    )

    # Datas da reserva
    data_inicio = models.DateTimeField('Data e hora de retirada')
    data_fim = models.DateTimeField('Data e hora de devolução prevista')
    data_devolucao_real = models.DateTimeField('Data de devolução real', blank=True, null=True)

    # Informações da solicitação
    motivo = models.TextField('Motivo da solicitação')
    destino = models.CharField('Destino', max_length=255, blank=True, null=True)
    passageiros = models.PositiveIntegerField('Quantidade de passageiros', default=1)

    # Status e aprovação
    status = models.CharField(
        'Status',
        max_length=20,
        choices=STATUS_CHOICES,
        default='pendente'
    )
    admin_aprovador = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name='reservas_aprovadas',
        blank=True,
        null=True,
        verbose_name='Administrador aprovador',
        limit_choices_to={'is_admin': True}
    )
    data_aprovacao = models.DateTimeField('Data da aprovação/negação', blank=True, null=True)
    observacao_admin = models.TextField('Observação do administrador', blank=True, null=True)

    # Metadados
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'Reserva'
        verbose_name_plural = 'Reservas'
        ordering = ['-criado_em']

    def __str__(self):
        return f"Reserva #{self.id} - {self.usuario.nome} → {self.veiculo}"

    def pode_editar(self):
        return self.status in ['pendente']

    def pode_cancelar(self):
        return self.status in ['pendente', 'aprovada']

    def esta_ativa(self):
        return self.status in ['aprovada', 'em_andamento']
