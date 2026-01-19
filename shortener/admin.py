from django.contrib import admin
from .models import ShortURL, Click

@admin.register(ShortURL)
class ShortURLAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "brand",
        "customer",
        "target_url",
        "clicks",
    )
    search_fields = ("code", "target_url")
    list_filter = ("brand", "customer")


@admin.register(Click)
class ClickAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "short_url",
        "ip",
        "created",
    )
    search_fields = ("ip", "short_url__code")
    list_filter = ("created",)
