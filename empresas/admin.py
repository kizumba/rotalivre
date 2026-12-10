from django.contrib import admin
from .models import Empresa
from colaboradores.models import Colaborador


class ColaboradorInline(admin.TabularInline):
    model = Colaborador
    extra = 1  # Number of extra forms to display   
    fields = ("nome", "cpf", "email", "telefone", "ativo_rota_livre", "aliquota")  # Fields to display in the inline form
    show_change_link = True  # Show a link to edit the related Colaborador object

    @admin.display(description="Alíquota")
    def get_aliquota_tax(self, obj):
        return obj.aliquota.tax if obj.aliquota else None



@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ("razao_social", "cnpj", "email", "telefone", "ativa")
    list_filter = ("ativa",)
    search_fields = ("razao_social", "cnpj", "email")   
    inlines = [ColaboradorInline]  # Add the Colaborador inline to the Empresa admin
