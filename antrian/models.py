from django.db import models

class Antrian(models.Model):
    nama_pelanggan = models.CharField(max_length=100)
    detail_barang = models.CharField(max_length=200)
    tanggal_ambil = models.DateField()
    status_diambil = models.BooleanField(default=False)
    waktu_input = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nama_pelanggan