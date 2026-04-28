from django.contrib import admin
from django.utils.html import format_html
from .models import APK, Rating, Comment, UserFavorite


@admin.register(APK)
class APKAdmin(admin.ModelAdmin):
    list_display = ['icon_preview', 'name', 'category', 'version', 'download_count', 'is_mod', 'is_featured', 'is_new', 'created_at']
    list_filter = ['category', 'is_mod', 'is_featured', 'is_new', 'created_at']
    search_fields = ['name', 'short_description', 'full_description']
    list_editable = ['is_mod', 'is_featured', 'is_new']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['download_count', 'view_count', 'created_at', 'updated_at']

    fieldsets = (
        ('Asosiy ma\'lumotlar', {
            'fields': ('name', 'slug', 'category', 'short_description', 'full_description')
        }),
        ('Versiya va texnik', {
            'fields': ('version', 'file_size', 'android_version')
        }),
        ('Rasmlar', {
            'fields': ('icon', 'screenshot1', 'screenshot2', 'screenshot3', 'screenshot4', 'screenshot5')
        }),
        ('Fayllar va linklar', {
            'fields': ('apk_file', 'telegram_link', 'youtube_preview')
        }),
        ('Statistika', {
            'fields': ('download_count', 'view_count')
        }),
        ('Badges', {
            'fields': ('is_mod', 'is_featured', 'is_new')
        }),
        ('Vaqt', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    def icon_preview(self, obj):
        if obj.icon:
            return format_html('<img src="{}" width="50" height="50" style="border-radius: 10px;" />', obj.icon.url)
        return "No Icon"

    icon_preview.short_description = 'Ikona'


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['user', 'apk', 'score', 'created_at']
    list_filter = ['score', 'created_at']
    search_fields = ['user__username', 'apk__name']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'apk', 'short_text', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'created_at']
    search_fields = ['user__username', 'apk__name', 'text']
    list_editable = ['is_approved']

    def short_text(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text

    short_text.short_description = 'Kommentariya'


@admin.register(UserFavorite)
class UserFavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'apk', 'created_at']
    search_fields = ['user__username', 'apk__name']


admin.site.site_header = "APKHub Premium Admin"
admin.site.site_title = "APKHub Admin"
admin.site.index_title = "APKHub boshqaruv paneli"