from django.contrib import admin
from .models import Pasien, Dokter, Obat, Resep

# Register your models here.
admin.site.register(Pasien)
admin.site.register(Dokter)
admin.site.register(Obat)
admin.site.register(Resep)