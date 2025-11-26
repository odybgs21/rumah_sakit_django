from rest_framework import viewsets
from .models import Pasien, Dokter, Obat, Resep
from .serializers import PasienSerializer, DokterSerializer, ObatSerializer, ResepSerializer

# Create your views here.
class PasienViewSet(viewsets.ModelViewSet):
    queryset = Pasien.objects.all()
    serializer_class = PasienSerializer

class DokterViewSet(viewsets.ModelViewSet):
    queryset = Dokter.objects.all()
    serializer_class = DokterSerializer

class ObatViewSet(viewsets.ModelViewSet):
    queryset = Obat.objects.all()
    serializer_class = ObatSerializer

class ResepViewSet(viewsets.ModelViewSet):
    queryset = Resep.objects.all()
    serializer_class = ResepSerializer