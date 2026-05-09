from django.urls import path
from . import views

urlpatterns = [
    path('', views.monitor_view, name='monitor'),
    # TAMBAHKAN BARIS INI:
    path('selesai/<int:item_id>/', views.selesai_view, name='selesai_antrian'),
]