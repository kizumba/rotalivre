from django.db import models


class TaxRate(models.Model):
    municipality = models.ForeignKey(
        "municipalities.Municipality", 
        on_delete=models.CASCADE
    )
    salary_range_min = models.DecimalField("Faixa Salarial Mínima",max_digits=10, decimal_places=2)
    salary_range_max = models.DecimalField("Faixa Salarial Máxima",max_digits=10, decimal_places=2)
    tax = models.DecimalField("Alíquota",max_digits=5, decimal_places=2)
    value = models.DecimalField("Valor",max_digits=2, decimal_places=1)

    class Meta:
        verbose_name = "Alíquota"
        verbose_name_plural = "Alíquotas"
        unique_together = ("municipality", "salary_range_min", "salary_range_max")

    def __str__(self):
        return f"{self.municipality.business_name} - R${self.salary_range_min} até R${self.salary_range_max}: R${self.tax}"