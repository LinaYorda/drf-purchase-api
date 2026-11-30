from django.contrib import admin
from .models import Country

# Register your models here.
@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'country_code', 'continent', 'vat_rate')
    list_filter = ('continent',)
    search_fields = ('name', 'country_code')

