from django.shortcuts import render
from rest_framework import viewsets
from .models import Sucursal, Clinica
from .serializers import SucursalSerializer, ClinicaSerializer

def index_view(request):
    """
    Vista para renderizar la interfaz gráfica del frontend.
    """
    return render(request, 'farmacia/index.html')

class SucursalViewSet(viewsets.ModelViewSet):
    """
    Vista (View) que maneja las operaciones CRUD para el modelo Sucursal.
    
    Esta clase implementa automáticamente:
    - GET /sucursales/ : Obtiene todos los registros.
    - GET /sucursales/{id}/ : Obtiene un sólo registro por su identificador.
    - POST /sucursales/ : Crea (inserta) un nuevo registro.
    - PUT/PATCH /sucursales/{id}/ : Actualiza un registro existente.
    - DELETE /sucursales/{id}/ : Elimina un registro de la base de datos.
    """
    queryset = Sucursal.objects.all()
    serializer_class = SucursalSerializer


class ClinicaViewSet(viewsets.ModelViewSet):
    """
    Vista (View) que maneja las operaciones CRUD para el modelo Clinica.
    
    Esta clase implementa automáticamente:
    - GET /clinicas/ : Obtiene todas las clínicas registradas.
    - GET /clinicas/{id}/ : Obtiene los detalles de una clínica específica.
    - POST /clinicas/ : Registra una nueva clínica.
    - PUT/PATCH /clinicas/{id}/ : Modifica la información de una clínica.
    - DELETE /clinicas/{id}/ : Elimina una clínica del sistema.
    """
    queryset = Clinica.objects.all()
    serializer_class = ClinicaSerializer