from django.db import models
from django.contrib.auth.models import User

class Empresa(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    razao_social = models.CharField(max_length=100)
    cnpj = models.CharField(max_length=14, unique=True)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=15)
    ativa = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"

    def __str__(self):
        return self.razao_social
