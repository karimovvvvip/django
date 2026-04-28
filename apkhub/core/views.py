from django.db import models
from django.shortcuts import render
from django.core.paginator import Paginator
from apk_manager.models import APK
from core.models import Category


def home_view(request):
    """Bosh sahifa - barcha bo'limlar"""
    # Featured APKlar (Tavsiya etilganlar)
    featured_apks = APK.objects.filter(is_featured=True).order_by('-download_count')[:8]

    # Agar featured bo'lmasa, eng ko'p yuklab olinganlarni olish
    if not featured_apks:
        featured_apks = APK.objects.all().order_by('-download_count')[:8]

    # Trending (eng ko'p ko'rilganlar)
    trending_apks = APK.objects.all().order_by('-view_count')[:8]

    # Yangi qo'shilganlar
    new_releases = APK.objects.all().order_by('-created_at')[:8]

    # Top downloads (Eng ko'p yuklab olinganlar)
    top_downloads = APK.objects.all().order_by('-download_count')[:8]

    # MOD APKlar
    mod_apks = APK.objects.filter(is_mod=True).order_by('-download_count')[:8]

    # Kategoriyalar
    categories = Category.objects.filter(is_active=True)
    for category in categories:
        category.apk_count = APK.objects.filter(category=category).count()

    context = {
        'featured_apks': featured_apks,
        'trending_apks': trending_apks,
        'new_releases': new_releases,
        'top_downloads': top_downloads,
        'mod_apks': mod_apks,
        'categories': categories,
    }
    return render(request, 'core/home.html', context)


def search_view(request):
    """Qidiruv funksiyasi"""
    query = request.GET.get('q', '')
    sort_by = request.GET.get('sort', '-download_count')

    apks = []
    count = 0

    if query:
        apks = APK.objects.filter(
            models.Q(name__icontains=query) |
            models.Q(short_description__icontains=query) |
            models.Q(full_description__icontains=query)
        )

        # Saralash
        if sort_by == 'download_count':
            apks = apks.order_by('-download_count')
        elif sort_by == 'created_at':
            apks = apks.order_by('-created_at')
        elif sort_by == 'name':
            apks = apks.order_by('name')
        else:
            apks = apks.order_by('-download_count')

        count = apks.count()

    context = {
        'query': query,
        'apks': apks,
        'count': count,
    }
    return render(request, 'core/search.html', context)