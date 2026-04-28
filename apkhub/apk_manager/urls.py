from django.urls import path
from . import views

app_name = 'apk_manager'

urlpatterns = [
    path('', views.apk_list_view, name='list'),
    path('add/', views.add_apk_view, name='add'),
    path('edit/<int:pk>/', views.edit_apk_view, name='edit'),
    path('delete/<int:pk>/', views.delete_apk_view, name='delete'),
    path('<slug:slug>/', views.apk_detail_view, name='detail'),
    path('download/<int:apk_id>/', views.download_apk_view, name='download'),
    path('rate/<int:apk_id>/', views.rate_apk_view, name='rate'),
    path('comment/<int:apk_id>/', views.comment_view, name='comment'),
]