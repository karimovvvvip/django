from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db import models
from .models import APK, Rating, Comment, UserFavorite
from .forms import APKForm
from core.models import Category


def apk_list_view(request):
    """APKlar ro'yxati"""
    apks = APK.objects.select_related('category').all()

    # Filter by category
    category_slug = request.GET.get('category')
    if category_slug:
        apks = apks.filter(category__slug=category_slug)

    # Filter MOD only
    mod_only = request.GET.get('mod')
    if mod_only:
        apks = apks.filter(is_mod=True)

    # Sort
    sort_by = request.GET.get('sort', '-created_at')
    valid_sorts = {
        '-download_count': '-download_count',
        '-created_at': '-created_at',
        'name': 'name',
    }
    if sort_by in valid_sorts:
        apks = apks.order_by(valid_sorts[sort_by])

    # Pagination
    paginator = Paginator(apks, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'categories': Category.objects.filter(is_active=True),
        'current_category': category_slug,
        'mod_only': mod_only,
        'sort_by': sort_by,
    }
    return render(request, 'apk/list.html', context)


def apk_detail_view(request, slug):
    """APK batafsil sahifasi"""
    apk = get_object_or_404(APK, slug=slug)

    # Ko'rishlar sonini oshirish
    apk.view_count += 1
    apk.save(update_fields=['view_count'])

    # Foydalanuvchi ma'lumotlari
    user_rating = None
    is_favorite = False
    if request.user.is_authenticated:
        user_rating = Rating.objects.filter(user=request.user, apk=apk).first()
        is_favorite = UserFavorite.objects.filter(user=request.user, apk=apk).exists()

    # Reyting
    ratings = Rating.objects.filter(apk=apk)
    avg_rating = ratings.aggregate(models.Avg('score'))['score__avg'] or 0

    # Kommentariyalar
    comments = apk.comments.filter(is_approved=True)[:20]

    # O'xshash APKlar
    related_apks = APK.objects.filter(category=apk.category).exclude(id=apk.id)[:6]

    context = {
        'apk': apk,
        'user_rating': user_rating,
        'is_favorite': is_favorite,
        'avg_rating': round(avg_rating, 1),
        'ratings_count': ratings.count(),
        'comments': comments,
        'related_apks': related_apks,
    }
    return render(request, 'apk/detail.html', context)


@staff_member_required
def add_apk_view(request):
    """Yangi APK qo'shish (faqat admin)"""
    if request.method == 'POST':
        form = APKForm(request.POST, request.FILES)
        if form.is_valid():
            apk = form.save()
            messages.success(request, f"✅ {apk.name} muvaffaqiyatli qo'shildi!")
            return redirect('apk_manager:detail', slug=apk.slug)
        else:
            messages.error(request, "Formani to'g'ri to'ldiring!")
    else:
        form = APKForm()

    return render(request, 'apk_manager/add_apk.html', {'form': form})


@staff_member_required
def edit_apk_view(request, pk):
    """APK ni tahrirlash (faqat admin)"""
    apk = get_object_or_404(APK, pk=pk)

    if request.method == 'POST':
        form = APKForm(request.POST, request.FILES, instance=apk)
        if form.is_valid():
            form.save()
            messages.success(request, f"✏️ {apk.name} muvaffaqiyatli yangilandi!")
            return redirect('apk_manager:detail', slug=apk.slug)
        else:
            messages.error(request, "Formani to'g'ri to'ldiring!")
    else:
        form = APKForm(instance=apk)

    return render(request, 'apk_manager/edit_apk.html', {'form': form, 'apk': apk})


@staff_member_required
def delete_apk_view(request, pk):
    """APK ni o'chirish (faqat admin)"""
    apk = get_object_or_404(APK, pk=pk)

    if request.method == 'POST':
        name = apk.name
        apk.delete()
        messages.success(request, f"🗑️ {name} o'chirildi!")
        return redirect('apk_manager:list')

    return render(request, 'apk_manager/delete_apk.html', {'apk': apk})


def download_apk_view(request, apk_id):
    """Yuklab olish tugmasi"""
    apk = get_object_or_404(APK, id=apk_id)

    # Yuklab olishlar sonini oshirish
    apk.download_count += 1
    apk.save(update_fields=['download_count'])

    # Telegram linkiga yo'naltirish
    if apk.download_url:
        return redirect(apk.download_url)
    else:
        messages.error(request, "Download link mavjud emas!")
        return redirect('apk_manager:detail', slug=apk.slug)


@login_required
def rate_apk_view(request, apk_id):
    """APK ga baho berish"""
    if request.method == 'POST':
        apk = get_object_or_404(APK, id=apk_id)
        score = int(request.POST.get('score', 0))

        if 1 <= score <= 5:
            rating, created = Rating.objects.update_or_create(
                user=request.user,
                apk=apk,
                defaults={'score': score}
            )
            messages.success(request, f"⭐ {score} yulduz baho berildi!")
        else:
            messages.error(request, "Noto'g'ri baho!")

    return redirect('apk_manager:detail', slug=apk.slug)


@login_required
def comment_view(request, apk_id):
    """Kommentariya qoldirish"""
    if request.method == 'POST':
        apk = get_object_or_404(APK, id=apk_id)
        text = request.POST.get('text', '').strip()

        if text:
            Comment.objects.create(
                user=request.user,
                apk=apk,
                text=text,
                is_approved=True
            )
            messages.success(request, "✅ Kommentariya qo'shildi!")
        else:
            messages.error(request, "Kommentariya bo'sh bo'lishi mumkin emas!")

    return redirect('apk_manager:detail', slug=apk.slug)