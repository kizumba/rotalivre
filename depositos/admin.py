from django.contrib import admin
from .models import Deposito, DepositoColaborador
from colaboradores.models import Colaborador
from empresas.models import Empresa
from municipalities.models import Municipality


class DepositoColaboradorInline(admin.TabularInline):
    model = DepositoColaborador
    extra = 1

    autocomplete_fields = ['colaborador'] 
    readonly_fields = ['valor_pago']

    def formfield_for_foreignkey(self, db_field, request, **kwargs):

        if db_field.name == "colaborador" and not request.user.is_superuser:
            kwargs["queryset"] = Colaborador.objects.filter(
                empresa__user=request.user
            )
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


@admin.register(Deposito)
class DepositoAdmin(admin.ModelAdmin):
    inlines = [DepositoColaboradorInline]
    list_display = ("empresa", "municipality", "valor_total",
                    "data_pagamento", "mes_referencia", "ano_referencia", "status")
    list_filter = ("empresa", "municipality", "status")
    readonly_fields = ("data_pagamento", "valor_total")
    search_fields = ("empresa__razao_social", "municipality__name")
    ordering = ("-data_pagamento",)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(empresa__user=request.user)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "empresa" and not request.user.is_superuser:
            kwargs["queryset"] = Empresa.objects.filter(user=request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
