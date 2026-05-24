from django.db import models
from django.utils import timezone

# 1. MODEL ANTRIAN AKTIF (Kita lengkapi lagi kolomnya yang hilang)
class Antrian(models.Model):
    nama_pelanggan = models.CharField(max_length=100)
    detail_barang = models.CharField(max_length=200)
    tanggal_ambil = models.DateField() # Menggunakan DateField karena inputnya tipe tanggal

# 2. MODEL RIWAYAT SELESAI
class RiwayatAntrian(models.Model):
    nama_pelanggan = models.CharField(max_length=100)
    barang = models.CharField(max_length=200)
    tanggal_pengambilan = models.DateTimeField(default=timezone.now) 

    def __str__(self):
        return f"{self.nama_pelanggan} - {self.barang}"