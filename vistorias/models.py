from django.db import models
from django.conf import settings
from reservas.models import Reserva


class Vistoria(models.Model):
    TIPO_CHOICES = [
        ('checkin', 'Check-in'),
        ('checkout', 'Check-out'),
    ]

    reserva = models.ForeignKey(
        Reserva,
        on_delete=models.CASCADE,
        related_name='vistorias',
        verbose_name='Reserva'
    )
    tipo = models.CharField(
        'Tipo de vistoria',
        max_length=10,
        choices=TIPO_CHOICES
    )
    realizada_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='vistorias_realizadas',
        verbose_name='Realizada por'
    )
    observacoes = models.TextField('Observações gerais', blank=True, null=True)
    data_hora = models.DateTimeField('Data e hora', auto_now_add=True)

    class Meta:
        verbose_name = 'Vistoria'
        verbose_name_plural = 'Vistorias'
        ordering = ['-data_hora']
        # Uma reserva só pode ter um checkin e um checkout
        constraints = [
            models.UniqueConstraint(
                fields=['reserva', 'tipo'],
                name='unique_vistoria_por_tipo'
            )
        ]

    def __str__(self):
        return f"Vistoria {self.get_tipo_display()} - Reserva #{self.reserva.id}"


class FotoVistoria(models.Model):
    DESCRICAO_CHOICES = [
        ('frente', 'Frente'),
        ('tras', 'Traseira'),
        ('lateral_esq', 'Lateral Esquerda'),
        ('lateral_dir', 'Lateral Direita'),
        ('painel', 'Painel / Interior'),
    ]

    vistoria = models.ForeignKey(
        Vistoria,
        on_delete=models.CASCADE,
        related_name='fotos',
        verbose_name='Vistoria'
    )
    foto = models.ImageField(
        'Foto',
        upload_to='vistorias/%Y/%m/',
        help_text='Foto do estado do veículo'
    )
    descricao = models.CharField(
        'Descrição',
        max_length=20,
        choices=DESCRICAO_CHOICES,
        blank=True,
        null=True
    )
    observacao = models.CharField('Observação', max_length=255, blank=True, null=True)
    upload_em = models.DateTimeField('Enviada em', auto_now_add=True)

    class Meta:
        verbose_name = 'Foto da Vistoria'
        verbose_name_plural = 'Fotos das Vistorias'
        ordering = ['vistoria', 'descricao']

    def __str__(self):
        return f"Foto {self.get_descricao_display() or 'Sem descrição'} - {self.vistoria}"
