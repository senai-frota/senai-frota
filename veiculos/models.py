from django.db import models


class Veiculo(models.Model):
    STATUS_CHOICES = [
        ('disponivel', 'Disponível'),
        ('em_uso', 'Em uso'),
        ('manutencao', 'Em manutenção'),
        ('inativo', 'Inativo'),
    ]

    COMBUSTIVEL_CHOICES = [
        ('gasolina', 'Gasolina'),
        ('etanol', 'Etanol'),
        ('diesel', 'Diesel'),
        ('flex', 'Flex'),
        ('eletrico', 'Elétrico'),
        ('hibrido', 'Híbrido'),
    ]

    placa = models.CharField('Placa', max_length=10, unique=True)
    modelo = models.CharField('Modelo', max_length=100)
    marca = models.CharField('Marca', max_length=100)
    ano = models.PositiveIntegerField('Ano')
    cor = models.CharField('Cor', max_length=50)
    tipo_combustivel = models.CharField(
        'Combustível',
        max_length=20,
        choices=COMBUSTIVEL_CHOICES,
        default='flex'
    )
    capacidade = models.PositiveIntegerField('Capacidade de passageiros', default=5)
    renavam = models.CharField('RENAVAM', max_length=20, blank=True, null=True)
    chassi = models.CharField('Chassi', max_length=30, blank=True, null=True)
    status = models.CharField(
        'Status',
        max_length=20,
        choices=STATUS_CHOICES,
        default='disponivel'
    )
    observacoes = models.TextField('Observações', blank=True, null=True)
    foto = models.ImageField('Foto do veículo', upload_to='veiculos/', blank=True, null=True)
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    class Meta:
        verbose_name = 'Veículo'
        verbose_name_plural = 'Veículos'
        ordering = ['marca', 'modelo']

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.placa})"
