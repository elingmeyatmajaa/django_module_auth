from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User
    list_display = ("email","full_name","is_staff","is_developer")
    ordering = ("email",)
    search_fields = ("email","full_name")
    fieldsets = (
        (None, {"fields": ("email","password")}),
        ("Personal", {"fields": ("full_name",)}),
        ("Permissions", {"fields": ("is_active","is_staff","is_developer","is_superuser","groups","user_permissions")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email","password1","password2","is_developer")
        }),
    )
