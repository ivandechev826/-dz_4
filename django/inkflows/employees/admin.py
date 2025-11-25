from django.contrib import admin
from .models import Employee, EmployeeImage

class EmployeeImageInline(admin.TabularInline):
    model = EmployeeImage
    extra = 1

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    inlines = [EmployeeImageInline]

@admin.register(EmployeeImage)
class EmployeeImageAdmin(admin.ModelAdmin):
    pass
