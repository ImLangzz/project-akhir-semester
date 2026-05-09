from django.db import models
from django.utils import timezone

class Antrian(models.Model):
    nama_pelanggan = models.CharField(max_length=100)
    nama_barang = models.CharField(max_length=200, null=True, blank=True)
    tanggal = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, default='Menunggu')

    def __str__(self):
        return self.nama_pelanggan