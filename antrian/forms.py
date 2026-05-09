from django import forms
from .models import PengambilanBarang

class PengambilanForm(forms.ModelForm):
    class Meta:
        model = PengambilanBarang
        fields = ['nama_pengambil', 'barang', 'tanggal_pengambilan']
        widgets = {
            'nama_pengambil': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Lengkap'}),
            'barang': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Contoh: Laptop, Kabel, Monitor'}),
            'tanggal_pengambilan': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }