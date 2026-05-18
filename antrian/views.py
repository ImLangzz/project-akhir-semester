from django.shortcuts import render, redirect, get_object_or_404
from .models import Antrian

def index(request):
    antrian_aktif = Antrian.objects.filter(status_diambil=False).order_by('-waktu_input')
    riwayat = Antrian.objects.filter(status_diambil=True)
    
    if request.method == "POST":
        nama = request.POST.get('nama')
        barang = request.POST.get('barang')
        tanggal = request.POST.get('tanggal')
        
        if nama and barang and tanggal:
            Antrian.objects.create(
                nama_pelanggan=nama.upper(),
                detail_barang=barang,
                tanggal_ambil=tanggal
            )
        return redirect('index')

    context = {
        'antrian_aktif': antrian_aktif,
        'riwayat_count': riwayat.count(),
        'aktif_count': antrian_aktif.count(),
    }
    return render(request, 'antrian/index.html', context)

def ambil_barang(request, pk):
    item = get_object_or_404(Antrian, pk=pk)
    item.status_diambil = True
    item.save()
    return redirect('index')

def edit_antrian(request, pk):
    item = get_object_or_404(Antrian, pk=pk)
    if request.method == "POST":
        item.nama_pelanggan = request.POST.get('nama').upper()
        item.detail_barang = request.POST.get('barang')
        item.tanggal_ambil = request.POST.get('tanggal')
        item.save()
        return redirect('index')
    return render(request, 'antrian/edit.html', {'item': item})

def hapus_riwayat(request):
    Antrian.objects.filter(status_diambil=True).delete()
    return redirect('index')