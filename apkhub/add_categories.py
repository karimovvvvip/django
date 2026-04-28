import os
import django

# Django sozlamalarini yuklash
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'apkhub.settings')
django.setup()

from core.models import Category

# Kategoriyalar ro'yxati
categories = [
    {'name': 'Action', 'slug': 'action', 'icon': 'fas fa-bolt'},
    {'name': 'Racing', 'slug': 'racing', 'icon': 'fas fa-car'},
    {'name': 'RPG', 'slug': 'rpg', 'icon': 'fas fa-dragon'},
    {'name': 'Offline', 'slug': 'offline', 'icon': 'fas fa-wifi-slash'},
    {'name': 'Multiplayer', 'slug': 'multiplayer', 'icon': 'fas fa-users'},
    {'name': 'Strategy', 'slug': 'strategy', 'icon': 'fas fa-chess'},
    {'name': 'Casual', 'slug': 'casual', 'icon': 'fas fa-gamepad'},
    {'name': 'Simulation', 'slug': 'simulation', 'icon': 'fas fa-city'},
    {'name': 'Sports', 'slug': 'sports', 'icon': 'fas fa-futbol'},
    {'name': 'Puzzle', 'slug': 'puzzle', 'icon': 'fas fa-puzzle-piece'},
]

# Kategoriyalarni qo'shish
print("=== KATEGORIYALAR QO'SHILMOQDA ===\n")

for cat in categories:
    obj, created = Category.objects.get_or_create(
        name=cat['name'],
        defaults={
            'slug': cat['slug'],
            'icon': cat['icon'],
            'is_active': True
        }
    )
    if created:
        print(f"✅ Qo'shildi: {cat['name']}")
    else:
        print(f"⚠️ Mavjud: {cat['name']}")

# Natijani ko'rish
print(f"\n📊 Jami kategoriyalar: {Category.objects.count()} ta")
print("\n📋 Kategoriyalar ro'yxati:")
for cat in Category.objects.all():
    print(f"   ID:{cat.id} | Nomi:{cat.name} | Slug:{cat.slug} | Icon:{cat.icon}")

print("\n✅ Kategoriyalar muvaffaqiyatli qo'shildi!")