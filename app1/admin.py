from django.contrib import admin
from .models import Customer,Product

@admin.register(Customer)
class CustomerAdminPanel(admin.ModelAdmin):
    list_display=("id","firstname","lastname",)
    search_fields=("firstname","lastname")
    list_display_links=("firstname",)
    ordering=("id",)
    list_editable=("lastname",)
    list_per_page=5
    
@admin.register(Product)
class ProductAdminPanel(admin.ModelAdmin):
    list_display=("id","title","price")
    search_fields=("title","description")
    list_display_links=("title",)
    ordering=("id",)
    list_per_page=5
    list_editable=("price",)
