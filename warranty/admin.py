from django.contrib import admin
from .models import Warranty


@admin.register(Warranty)
class WarrantyAdmin(admin.ModelAdmin):
    list_display = ('item_name', 'user', 'expiry_date', 'uploaded_at')
    list_filter = ('expiry_date', 'user')
    search_fields = ('item_name',)
    # No custom has_delete_permission override, so delete is enabled by default
