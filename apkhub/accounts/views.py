from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm
from apk_manager.models import UserFavorite, Rating, Comment


def register_view(request):
    """Ro'yxatdan o'tish"""
    if request.user.is_authenticated:
        return redirect('core:home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"🎉 Xush kelibsiz, {user.first_name}!")
            return redirect('core:home')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    """Kirish"""
    if request.user.is_authenticated:
        return redirect('core:home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"👋 Xush kelibsiz, {user.first_name}!")
                next_url = request.GET.get('next', 'core:home')
                return redirect(next_url)
        else:
            messages.error(request, "❌ Username yoki parol noto'g'ri!")
    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    """Chiqish"""
    logout(request)
    messages.info(request, "👋 Siz tizimdan chiqdingiz!")
    return redirect('core:home')


@login_required
def profile_view(request):
    """Foydalanuvchi profili"""
    favorites = UserFavorite.objects.filter(user=request.user).select_related('apk')
    comments = request.user.comments.all().select_related('apk')[:10]
    ratings = request.user.ratings.all().select_related('apk')

    # Umumiy yuklab olishlar soni
    total_downloads = sum([fav.apk.download_count for fav in favorites])

    # O'rtacha reyting
    if ratings:
        avg_rating = sum([r.score for r in ratings]) / ratings.count()
    else:
        avg_rating = 0

    context = {
        'favorites': favorites,
        'comments': comments,
        'ratings': ratings,
        'total_downloads': total_downloads,
        'avg_rating': round(avg_rating, 1),
    }
    return render(request, 'accounts/profile.html', context)


@login_required
def toggle_favorite(request, apk_id):
    """Sevimlilarga qo'shish yoki o'chirish"""
    from apk_manager.models import APK
    apk = get_object_or_404(APK, id=apk_id)

    favorite, created = UserFavorite.objects.get_or_create(
        user=request.user,
        apk=apk
    )

    if not created:
        favorite.delete()
        messages.info(request, f"💔 {apk.name} sevimlilardan o'chirildi")
    else:
        messages.success(request, f"❤️ {apk.name} sevimlilarga qo'shildi")

    return redirect(request.META.get('HTTP_REFERER', 'core:home'))