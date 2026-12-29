from django.contrib import admin
from .models import Customer

@admin.register(Customer)
class CustomizationAdminPanel(admin.ModelAdmin):
    list_display=("id","firstname","lastname",)
    search_fields=("firstname","lastname")
    list_display_links=("firstname",)
    ordering=("id",)
    list_editable=("lastname",)
    list_per_page=5
    
