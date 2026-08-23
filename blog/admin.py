from django.utils.html import format_html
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
        'post_likes'
    )
    def post_likes(self,obj):
        return obj.likes
    post_likes.short_description = '喜欢你'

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

@admin.register(models.ArticleImage)
class ArticleImageAdmin(admin.ModelAdmin):
    list_display = (
        'preview',
        'image', # 只会显示相对路由——没有拼接的那种
        'image_url',
        'markdown_code',
        'uploaded_at',
    )

    # 循环每一个articleimage对象
    def image_url(self, obj):
        return obj.image.url
    # 自定义字段表头
    image_url.short_description = 'md图片访问链接'

    def markdown_code(self, obj):
        return f'![图片]({obj.image.url})'
    markdown_code.short_description = 'md完整图片引用'

    def preview(self,obj):
        if obj.image:
            # format_html可以安全地构造html，如果使用普通的格式化字符串不会被当成html渲染
            return format_html(
                '<img src="{}" style="width:80px;height:80px;object-fit:cover;border-radius:6px;" />',
                obj.image.url,
            )
        else:
            return "-"
    preview.short_description = '缩略图'
