from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PasienViewSet, DokterViewSet, ObatViewSet, ResepViewSet

router = DefaultRouter()
router.register(r'pasien', PasienViewSet, basename='pasien')
router.register(r'dokter', DokterViewSet, basename='dokter')
router.register(r'obat', ObatViewSet, basename='obat')
router.register(r'resep', ResepViewSet, basename='resep')

urlpatterns = [
    path('', include(router.urls)),
    # path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]