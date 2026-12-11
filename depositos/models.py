from django.db import models
from empresas.models import Empresa
from municipalities.models import Municipality
from colaboradores.models import Colaborador


class Deposito(models.Model):

    class MesChoices(models.TextChoices):
        JANEIRO = 'Janeiro', 'Janeiro'
        FEVEREIRO = 'Fevereiro', 'Fevereiro'
        MARCO = 'Março', 'Março'
        ABRIL = 'Abril', 'Abril'
        MAIO = 'Maio', 'Maio'
        JUNHO = 'Junho', 'Junho'
        JULHO = 'Julho', 'Julho'
        AGOSTO = 'Agosto', 'Agosto'
        SETEMBRO = 'Setembro', 'Setembro'
        OUTUBRO = 'Outubro', 'Outubro'
        NOVEMBRO = 'Novembro', 'Novembro'
        DEZEMBRO = 'Dezembro', 'Dezembro'

    empresa = models.ForeignKey(
        Empresa, on_delete=models.CASCADE, related_name="depositos")
    municipality = models.ForeignKey(
        Municipality, on_delete=models.CASCADE, related_name="depositos")

    colaboradores = models.ManyToManyField(
        to=Colaborador, blank=True,
        through='DepositoColaborador',
        through_fields=('deposito', 'colaborador'),
        related_name='depositos'
    )

    valor_total = models.DecimalField(
        max_digits=10, decimal_places=2, default=0, editable=False)
    data_pagamento = models.DateTimeField(auto_now_add=True)
    mes_referencia = models.CharField(max_length=10, choices=MesChoices.choices)  
    ano_referencia = models.CharField(max_length=4)  
    imagem_comprovante = models.ImageField(
        upload_to="depositos/comprovantes/", null=True, blank=True)

    status_choices = [
        ('ativo', 'Ativo'),
        ('inativo', 'Inativo'),
        ('pendente', 'Pendente'),
        ('pago', 'Pago'),
        ('cancelado', 'Cancelado'),
    ]

    status = models.CharField(
        max_length=20, choices=status_choices, default='pendente')

    class Meta:
        verbose_name = "Depósito"
        verbose_name_plural = "Depósitos"
        ordering = ["-data_pagamento"]  

    def __str__(self):
        return f"{self.empresa.razao_social} - {self.mes_referencia}/{self.ano_referencia}"


class DepositoColaborador(models.Model):
    deposito = models.ForeignKey(Deposito, on_delete=models.CASCADE)
    colaborador = models.ForeignKey(Colaborador, on_delete=models.CASCADE)
    valor_pago = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True)

    class Meta:
        verbose_name = "Depósito Colaborador"
        verbose_name_plural = "Depósitos Colaboradores"
        unique_together = ('deposito', 'colaborador')  

    def save(self, *args, **kwargs):
        if not self.valor_pago and self.colaborador_id:
            self.valor_pago = self.colaborador.aliquota.tax if self.colaborador.aliquota else 0
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.deposito} - {self.colaborador.nome}"
