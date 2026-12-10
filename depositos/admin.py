from django.contrib import admin
from .models import Deposito, DepositoColaborador
from colaboradores.models import Colaborador
from empresas.models import Empresa
from municipalities.models import Municipality

class DepositoColaboradorInline(admin.TabularInline):
    model = DepositoColaborador
    extra = 1  # Number of extra forms to display
    autocomplete_fields = ['colaborador']  # Enable autocomplete for Colaborador field
    readonly_fields = ['valor_pago']  # Make valor_pago read-only in the inline

@admin.register(Deposito)
class DepositoAdmin(admin.ModelAdmin):
    inlines = [DepositoColaboradorInline]
    list_display = ("empresa", "municipality", "valor_total", "data_pagamento", "mes_referencia", "ano_referencia", "status")
    list_filter = ("empresa", "municipality", "status")
    readonly_fields = ("data_pagamento", "valor_total")  # Make data_pagamento and valor_total read-only
    search_fields = ("empresa__razao_social", "municipality__name")
    ordering = ("-data_pagamento",)

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        return queryset.select_related("empresa", "municipality").prefetch_related("colaboradores")
