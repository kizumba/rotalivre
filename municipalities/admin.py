from django.contrib import admin
from municipalities.models import Municipality


@admin.register(Municipality)
class MunicipalityAdmin(admin.ModelAdmin):
    list_display = ("business_name", "state", "email", "phone", "cnpj", "is_active")
    list_filter = ("state", "is_active")
    search_fields = ("business_name", "email", "cnpj")

