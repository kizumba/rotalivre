from django.contrib import admin
from .models import Empresa
from colaboradores.models import Colaborador


class ColaboradorInline(admin.TabularInline):
    model = Colaborador
    extra = 1  
    fields = ("nome", "cpf", "email", "telefone", "ativo_rota_livre", "aliquota")  
    show_change_link = True  

    @admin.display(description="Alíquota")
    def get_aliquota_tax(self, obj):
        return obj.aliquota.tax if obj.aliquota else None



@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ("razao_social", "cnpj", "email", "telefone", "ativa")
    list_filter = ("ativa",)
    search_fields = ("razao_social", "cnpj", "email")   
    # Esse campos precisa ser desativado via código
    # Criar formulário de cadastro da empresa
    readonly_fields = ("user",)
    inlines = [ColaboradorInline]  

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(user=request.user)  

    def get_readonly_fields(self, request, obj=None):
        if request.user.is_superuser:
            return ()  
        return ("user",)

    def save_model(self, request, obj, form, change):
        if not change and not request.user.is_superuser:
            obj.user = request.user
        super().save_model(request, obj, form, change)