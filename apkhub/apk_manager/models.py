from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from django.contrib.auth.models import User
from core.models import Category


class APK(models.Model):
    # Basic Info
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='apks')

    # Version & Technical
    version = models.CharField(max_length=50, default="1.0.0")
    file_size = models.CharField(max_length=50, default="45 MB", help_text="e.g., 45 MB")
    android_version = models.CharField(max_length=50, default="5.0+")

    # Content
    short_description = models.TextField(max_length=300, default="")
    full_description = models.TextField(default="")

    # Media
    icon = models.ImageField(upload_to='icons/', blank=True, null=True)
    screenshot1 = models.ImageField(upload_to='screenshots/', blank=True, null=True)
    screenshot2 = models.ImageField(upload_to='screenshots/', blank=True, null=True)
    screenshot3 = models.ImageField(upload_to='screenshots/', blank=True, null=True)

    # Download Link (Telegram)
    download_url = models.URLField(max_length=500, blank=True, null=True, help_text="Telegram kanal yoki guruh linki")

    # YouTube preview
    youtube_preview = models.URLField(blank=True, null=True)

    # Statistics
    download_count = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)

    # Badges
    is_mod = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    is_new = models.BooleanField(default=True)

    # Dates
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} v{self.version}"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while APK.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('apk_manager:detail', kwargs={'slug': self.slug})

    def increment_download(self):
        self.download_count += 1
        self.save(update_fields=['download_count'])

    def increment_view(self):
        self.view_count += 1
        self.save(update_fields=['view_count'])


class UserFavorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    apk = models.ForeignKey(APK, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'apk']

    def __str__(self):
        return f"{self.user.username} - {self.apk.name}"


class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='ratings')
    apk = models.ForeignKey(APK, on_delete=models.CASCADE, related_name='ratings')
    score = models.IntegerField(choices=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['user', 'apk']

    def __str__(self):
        return f"{self.user.username} - {self.apk.name}: {self.score}⭐"


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    apk = models.ForeignKey(APK, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField(max_length=1000)
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.apk.name[:30]}"