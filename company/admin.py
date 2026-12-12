from django.contrib import admin
from .models import Company


# Register your models here.
class CompanyAdmin(admin.ModelAdmin):
    list_display=(
        'id',
        'company_name',
        'email',
        'phone',
        'website',
        'status',
        'date'
    )
admin.site.register(Company,CompanyAdmin)
