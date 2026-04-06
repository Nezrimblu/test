from django.contrib import admin
from .models import Product, Article, FAQ, CompanyInfo

class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'price', 'stock', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'description')
    list_editable = ('price', 'stock')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'image', 'category')
        }),
        ('Цены и наличие', {
            'fields': ('price', 'stock')
        }),
        ('Дополнительно', {
            'fields': ('created_at',)
        }),
    )

class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'content_type', 'created_at', 'is_published')
    list_filter = ('content_type', 'is_published', 'created_at')
    search_fields = ('title', 'content')
    list_editable = ('is_published',)
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'content', 'image', 'content_type')
        }),
        ('Публикация', {
            'fields': ('is_published', 'created_at', 'updated_at')
        }),
    )

class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')
    list_editable = ('order', 'is_active')

class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ('title', 'updated_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'content', 'image')
        }),
        ('Контактная информация', {
            'fields': ('phone', 'email', 'address')
        }),
    )

admin.site.register(Product, ProductAdmin)
admin.site.register(Article, ArticleAdmin)
admin.site.register(FAQ, FAQAdmin)
admin.site.register(CompanyInfo, CompanyInfoAdmin)