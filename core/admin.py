from django.contrib import admin
from .models import (
    Brand,
    Domain,
    Customer,
    CustomerDomain,
    BrandUser,
)

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "domain",
        "app_name",
        "rate_limit_per_minute",
        "api_key",
    )
    search_fields = ("name", "domain", "app_name")
    readonly_fields = ("api_key",)


@admin.register(Domain)
class DomainAdmin(admin.ModelAdmin):
    list_display = ("id", "hostname", "brand", "verified")
    list_filter = ("verified", "brand")
    search_fields = ("hostname",)


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "brand", "owner")
    search_fields = ("name",)
    list_filter = ("brand",)


@admin.register(CustomerDomain)
class CustomerDomainAdmin(admin.ModelAdmin):
    list_display = ("id", "hostname", "customer", "verified")
    list_filter = ("verified",)
    search_fields = ("hostname",)


@admin.register(BrandUser)
class BrandUserAdmin(admin.ModelAdmin):
    list_display = ("id", "brand", "user")
    list_filter = ("brand", "user")
