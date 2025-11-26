from django.db import models
from django.utils import timezone

# Create your models here.
class Pasien(models.Model):
    nama = models.CharField(max_length=100)
    umur = models.IntegerField()
    alamat = models.TextField()
    nomor_telepon = models.CharField(max_length=20, default=('0'))
    tanggal_lahir = models.DateField(default=timezone.now)

    def __str__(self):
        return self.nama
    
class Dokter(models.Model):
    nama = models.CharField(max_length=100)
    spesialisasi = models.CharField(max_length=100)

    def __str__(self):
        return self.nama
    
class Obat(models.Model):
    nama = models.CharField(max_length=100)
    deskripsi = models.TextField()
    stok = models.IntegerField()

    def __str__(self):
        return self.nama    
    
class Resep(models.Model):
    pasien = models.ForeignKey(Pasien, on_delete=models.CASCADE)
    dokter = models.ForeignKey(Dokter, on_delete=models.CASCADE)
    obat = models.ForeignKey(Obat, on_delete=models.CASCADE)
    dosis = models.CharField(max_length=100)
    tanggal_resep = models.DateField()

    def __str__(self):
        return f"Resep: {self.obat.nama} untuk {self.pasien.nama} oleh {self.dokter.nama}"