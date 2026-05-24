from django.shortcuts import render, redirect, get_object_or_404
from .models import Antrian, RiwayatAntrian
from django.utils import timezone

# 1. HALAMAN UTAMA (MENAMPILKAN DAFTAR AKTIF, INPUT FORM, & RIWAYAT)
def halaman_utama(request):
    if request.method == 'POST':
        nama = request.POST.get('nama')
        barang = request.POST.get('barang')
        tanggal = request.POST.get('tanggal')
        
        if nama and barang and tanggal:
            Antrian.objects.create(
                nama_pelanggan=nama,
                detail_barang=barang,
                tanggal_ambil=tanggal
            )
            return redirect('halaman_utama')

    antrian_aktif = Antrian.objects.all()
    aktif_count = antrian_aktif.count()
    
    semua_riwayat = RiwayatAntrian.objects.all().order_by('-tanggal_pengambilan')
    riwayat_count = semua_riwayat.count()
    
    context = {
        'antrian_aktif': antrian_aktif,
        'aktif_count': aktif_count,
        'semua_riwayat': semua_riwayat,
        'riwayat_count': riwayat_count,
        'now': timezone.now(),
    }
    return render(request, 'antrian/index.html', context)


# 2. FUNGSI TOMBOL CENTANG (PINDAH DARI AKTIF KE RIWAYAT)
def ambil_barang(request, pk):
    antrian = get_object_or_404(Antrian, pk=pk)
    
    # Pindahkan data ke tabel RiwayatAntrian sebelum dihapus
    RiwayatAntrian.objects.create(
        nama_pelanggan=antrian.nama_pelanggan,
        barang=antrian.detail_barang,
        tanggal_pengambilan=timezone.now()
    )
    
    # Hapus dari antrean aktif
    antrian.delete()
    return redirect('halaman_utama')


# 3. FUNGSI TOMBOL SAMPAH (MENGHAPUS RIWAYAT SELESAI)
def hapus_riwayat(request, pk):
    riwayat = get_object_or_404(RiwayatAntrian, pk=pk)
    riwayat.delete()
    return redirect('halaman_utama')


# 4. FUNGSI EDIT ANTREAN AKTIF
def edit_antrian(request, pk):
    antrian = get_object_or_404(Antrian, pk=pk)
    if request.method == 'POST':
        antrian.nama_pelanggan = request.POST.get('nama')
        antrian.detail_barang = request.POST.get('barang')
        antrian.tanggal_ambil = request.POST.get('tanggal')
        antrian.save()
        return redirect('halaman_utama')
    
    return render(request, 'antrian/edit.html', {'antrian': antrian})