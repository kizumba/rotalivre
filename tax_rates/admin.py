from django.contrib import admin
from .models import TaxRate

@admin.register(TaxRate)
class TaxRateAdmin(admin.ModelAdmin):
    list_display = ("municipality", "salary_range_min", "salary_range_max", "tax", "value")
    list_filter = ("municipality",)
    search_fields = ("municipality__name",)