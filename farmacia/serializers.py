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
    Transforma los datos de los modelos a tipos de datos nativos de Python que
    luego pueden ser fácilmente renderizados a JSON.
    """
    class Meta:
        model = Clinica
        fields = '__all__'