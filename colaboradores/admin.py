from django.contrib import admin
from .models import Colaborador


@admin.register(Colaborador)
class ColaboradorAdmin(admin.ModelAdmin):
    list_display = ("nome", "cpf", "email", "telefone",
                    "empresa", "ativo_rota_livre", "get_aliquota_tax")
    list_filter = ("empresa", "ativo_rota_livre")
    search_fields = ("nome", "email", "telefone")
    exclude = ("empresa",)  

    @admin.display(description="Alíquota")
    def get_aliquota_tax(self, obj):
        return obj.aliquota.tax if obj.aliquota else None

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        
        return qs.filter(empresa__user=request.user)

    def save_model(self, request, obj, form, change):
        if not change:  
            obj.empresa = request.user.empresa  
        super().save_model(request, obj, form, change)