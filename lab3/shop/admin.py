from django.contrib import admin
from django.utils.html import format_html

from .models import Buyer, Cart, CartItem, Product


@admin.register(Buyer)
class BuyerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email']
    search_fields = ['name', 'email']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']
    search_fields = ['name']


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    inlines = [CartItemInline]
    list_display = [
        'id',
        'buyer_display',
        'status',
        'created_at',
        'is_active',
        'total_quantity_display',
        'total_cost_display',
    ]
    list_filter = ['status', 'is_active', ('created_at', admin.DateFieldListFilter)]
    search_fields = ['buyer__name', 'buyer__email']
    date_hierarchy = 'created_at'
    readonly_fields = ['created_at', 'total_quantity_display', 'total_cost_display']

    fieldsets = (
        (None, {'fields': ('buyer', 'status', 'is_active', 'created_at')}),
        ('Итого', {'fields': ('total_quantity_display', 'total_cost_display')}),
    )

    class Media:
        css = {'all': ('shop/admin_cart.css',)}

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .select_related('buyer')
            .prefetch_related('items__product')
        )

    @admin.display(description='Покупатель', ordering='buyer__name')
    def buyer_display(self, obj):
        if obj.is_active:
            return obj.buyer.name
        return format_html(
            '<span class="cart-inactive">{}</span>',
            obj.buyer.name,
        )

    @admin.display(description='Кол-во единиц')
    def total_quantity_display(self, obj):
        if not obj.pk:
            return '—'
        return obj.total_quantity

    @admin.display(description='Сумма, ₽')
    def total_cost_display(self, obj):
        if not obj.pk:
            return '—'
        return f'{obj.total_cost:.2f}'
