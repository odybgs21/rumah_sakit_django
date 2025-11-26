from rest_framework import serializers
from .models import Pasien, Dokter, Obat, Resep

class PasienSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pasien
        fields = '__all__'

class DokterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dokter
        fields = '__all__'

class ObatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Obat
        fields = '__all__'
         
class ResepSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resep
        fields = '__all__'