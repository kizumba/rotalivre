from django.contrib import admin
from .models import Colaborador


@admin.register(Colaborador)
class ColaboradorAdmin(admin.ModelAdmin):
    list_display = ("nome", "cpf", "email", "telefone",
                    "empresa", "ativo_rota_livre", "get_aliquota_tax")
    list_filter = ("empresa", "ativo_rota_livre")
    search_fields = ("nome", "email", "telefone")

    @admin.display(description="Alíquota")
    def get_aliquota_tax(self, obj):
        return obj.aliquota.tax if obj.aliquota else None 