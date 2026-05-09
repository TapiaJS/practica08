from django.db import models

class Sucursal(models.Model):
    """
    Modelo que representa la tabla 'Sucursal' en la base de datos.
    Almacena la ubicación y contacto de las sucursales del sistema.
    """
    # Usamos db_column para que Python use minúsculas (buena práctica) 
    # pero busque el formato exacto en PostgreSQL (si es que existe alguna mayúscula).
    id_sucursal = models.AutoField(primary_key=True, db_column='idsucursal')
    nombre_sucursal = models.CharField(max_length=50, db_column='nombresucursal')
    calle = models.CharField(max_length=50, db_column='calle')
    numero_exterior = models.IntegerField(db_column='numeroexterior')
    numero_interior = models.IntegerField(null=True, blank=True, db_column='numerointerior')
    colonia = models.CharField(max_length=50, db_column='colonia')
    estado = models.CharField(max_length=30, db_column='estado')
    telefono = models.CharField(max_length=15, db_column='telefono')

    class Meta:
        db_table = 'sucursal' # Le dice a Django el nombre exacto de la tabla en SQL
        managed = False # Le dice a Django que NO modifique la tabla porque ya fue creada en el DDL.sql

    def __str__(self):
        return f"{self.nombre_sucursal} - {self.estado}"


class Clinica(models.Model):
    """
    Modelo que representa la tabla 'Clinica' en la base de datos.
    Representa las clínicas médicas integradas dentro de una sucursal.
    """
    id_clinica = models.AutoField(primary_key=True, db_column='idclinica')
    nombre_clinica = models.CharField(max_length=50, db_column='nombreclinica')
    num_cuarto = models.IntegerField(db_column='numcuarto')
    
    # Al tener UNIQUE en SQL, usamos OneToOneField en vez de ForeignKey
    # on_delete=models.RESTRICT refleja la ON DELETE RESTRICT de SQL
    sucursal = models.OneToOneField(
        Sucursal, 
        on_delete=models.RESTRICT, 
        db_column='idsucursal'
    )

    class Meta:
        db_table = 'clinica'
        managed = False

    def __str__(self):
        return self.nombre_clinica