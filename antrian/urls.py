from django.urls import path
from . import views

urlpatterns = [
    path('', views.halaman_utama, name='halaman_utama'),
    path('ambil-barang/<int:pk>/', views.ambil_barang, name='ambil_barang'),
    path('hapus-riwayat/<int:pk>/', views.hapus_riwayat, name='hapus_riwayat'),
    path('edit-antrian/<int:pk>/', views.edit_antrian, name='edit_antrian'),
]