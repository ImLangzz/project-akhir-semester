from django.shortcuts import render, redirect, get_object_or_404
from .models import Antrian

def monitor_view(request):
    if request.method == "POST":
        input_nama = request.POST.get('nama_pelanggan')
        input_barang = request.POST.get('nama_barang')
        input_tanggal = request.POST.get('tanggal')

        if input_nama:
            Antrian.objects.create(
                nama_pelanggan=input_nama,
                nama_barang=input_barang,
                tanggal=input_tanggal if input_tanggal else None
            )
        return redirect('monitor')

    # HANYA tampilkan data yang statusnya BUKAN 'Selesai'
    data_antrian = Antrian.objects.exclude(status='Selesai').order_by('-id')

    return render(request, 'antrian/index.html', {
        'data_antrian': data_antrian
    })

# FUNGSI BARU UNTUK MENYELESAIKAN ANTRIAN
def selesai_view(request, item_id):
    # Cari data berdasarkan ID
    item = get_object_or_404(Antrian, id=item_id)
    # Ubah statusnya menjadi Selesai
    item.status = 'Selesai'
    item.save()
    # Kembali ke halaman utama
    return redirect('monitor')