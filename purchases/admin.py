from django.contrib import admin
from .models import PurchasedItem, Purchase

# Register your models here.
class PurchasedItemInline(admin.TabularInline):
    model = PurchasedItem
    extra = 0

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ('id', 'city', 'country', 'purchase_date', 'price')
    list_filter = ('country', 'country__continent')
    search_fields = ('street_address', 'city', 'postal_code')
    inlines = [PurchasedItemInline]