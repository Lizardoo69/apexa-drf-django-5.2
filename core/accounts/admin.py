from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User,Profile
# Register your models here.

class CustomUserAdmin(UserAdmin):
    model = User 
    list_display = ('email', 'is_superuser', 'is_active')
    list_filter = ('email', 'first_name', 'is_staff', 'is_active', 'is_verified')
    search_fields = ('email', 'first_name')
    ordering = ('email',)

    fieldsets = (
        ('Authentication', {'fields': ('email', 'password')}),
        ('permisions', {'fields': ('is_superuser', 'is_staff', 'is_active', 'is_verified')}),
        ('important dates', {'fields': ('last_login',)}),
    )

    add_fieldsets = ((None, {
        'classes': ('wide',),
        'fields': ('email', 'password1', 'password2', 'is_superuser', 'is_staff', 'is_active', 'is_verified')}
        ),
    )


admin.site.register(Profile)
admin.site.register(User, CustomUserAdmin)