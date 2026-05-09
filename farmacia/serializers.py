from rest_framework import serializers
from .models import Sucursal, Clinica

class SucursalSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Sucursal.
    Convierte los objetos de la base de datos a formato JSON y viceversa.
    """
    class Meta:
        model = Sucursal
        # '__all__' le dice a Django que convierta TODAS las columnas de la tabla
        fields = '__all__'


class ClinicaSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Clinica.
    """
    class Meta:
        model = Clinica
        fields = '__all__'