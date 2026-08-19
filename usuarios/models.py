from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.contrib.auth.base_user import BaseUserManager
from django.db import models


class UsuarioManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, matricula, nome, password=None, **extra_fields):
        if not matricula:
            raise ValueError('A matrícula deve ser fornecida')
        if not nome:
            raise ValueError('O nome deve ser fornecido')

        user = self.model(matricula=matricula, nome=nome, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, matricula, nome, password=None, **extra_fields):
        extra_fields.setdefault('is_admin', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_admin') is not True:
            raise ValueError('Superuser must have is_admin=True.')

        return self.create_user(matricula, nome, password, **extra_fields)


class Usuario(AbstractBaseUser, PermissionsMixin):
    matricula = models.CharField(
        'Matrícula',
        max_length=50,
        unique=True,
        help_text='Número de matrícula do funcionário no SENAI'
    )
    nome = models.CharField('Nome completo', max_length=150)
    email = models.EmailField('E-mail', blank=True, null=True)
    telefone = models.CharField('Telefone', max_length=20, blank=True, null=True)
    setor = models.CharField('Setor', max_length=100, blank=True, null=True)

    is_admin = models.BooleanField('Administrador', default=False)
    is_active = models.BooleanField('Ativo', default=True)
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)
    atualizado_em = models.DateTimeField('Atualizado em', auto_now=True)

    USERNAME_FIELD = 'matricula'
    REQUIRED_FIELDS = ['nome']

    objects = UsuarioManager()

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.matricula})"

    @property
    def is_staff(self):
        return self.is_admin
