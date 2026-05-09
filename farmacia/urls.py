"""
Módulo de enrutamiento para la aplicación 'farmacia'.

Define las rutas para la interfaz gráfica y los endpoints de la API REST generados
automáticamente mediante DefaultRouter.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SucursalViewSet, ClinicaViewSet, index_view

# Creamos el enrutador
router = DefaultRouter()
# Registramos nuestras vistas
router.register(r'sucursales', SucursalViewSet)
router.register(r'clinicas', ClinicaViewSet)

# Exponemos las rutas
urlpatterns = [
    path('ui/', index_view, name='frontend'),
    path('', include(router.urls)),
]