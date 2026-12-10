from django.db import models
from tax_rates.models import TaxRate
from empresas.models import Empresa

class Colaborador(models.Model):
    nome = models.CharField(max_length=100)
    cpf = models.CharField(max_length=14, unique=True)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)
    ativo_rota_livre = models.BooleanField(default=True)

    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name="colaboradores")
    aliquota = models.ForeignKey(TaxRate, on_delete=models.SET_NULL, null=True, blank=True)

    class Meta:
        verbose_name = "Colaborador"
        verbose_name_plural = "Colaboradores"

    def __str__(self):
        return f"{self.nome} ({self.empresa.razao_social})"
