from django.contrib import admin
from .models import Category, Project


# Register your models here.


# registering category model
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ('name',)
    ordering = ('name',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('project_name', 'status', 'is_featured', 'created_by', 'created_at')
    search_fields = ('project_name', 'project_description')
    list_filter = ('status', 'is_featured', 'project_category', 'created_by')
    prepopulated_fields = {'slug': ('project_name',)}
    filter_horizontal = ('project_category',)
    readonly_fields = ('created_by', 'created_at', 'updated_at')
    list_editable = ('status', 'is_featured')
    ordering = ('-created_at',)

    def save_model(self, request, obj, form, change):
        if not change:  # Only set created_by on creation
            obj.created_by = request.user
        super().save_model(request, obj, form, change)
