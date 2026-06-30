
from django.contrib import admin
from .models import Order, OrderItem, Coupon


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'code',
        'discount_percentage',
        'active'
    )

    list_filter = (
        'active',
    )

    search_fields = (
        'code',
    )


class OrderItemInline(admin.TabularInline):

    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'final_amount',
        'status',
        'payment_status',
        'created_at'
    )

    list_filter = (
        'status',
        'payment_status',
        'created_at'
    )

    search_fields = (
        'user__username',
    )

    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'order',
        'product',
        'quantity',
        'price'
    )