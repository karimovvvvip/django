from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
    path('apk/', include('apk_manager.urls')),
]

# 🔴 AYNAN BU QISM MUHIM! 🔴
if settings.DEBUG:
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns
    # Media fayllar uchun
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # Statik fayllar uchun (ixtiyoriy, lekin qo‘shish zararsiz)
    urlpatterns += staticfiles_urlpatterns()