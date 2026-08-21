from django.contrib import admin
from . import models
# Register your models here.
@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(models.Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(models.Post)
class PostAdmin(admin.ModelAdmin):
    # 需要直接显示的字段，否则需要点进去详细页才会显示
    list_display = (
        'title',
        'category',
        'created_at',
        'updated_at',
    )
    # 自动生成的搜索框，生成的是元组内容或的结果
    search_fields = (
        'title',
        'content',
    )
    # 筛选器，通过admin右侧filter可以进行筛选
    list_filter = (
        'category',
        'created_at',
        'updated_at',
    )

