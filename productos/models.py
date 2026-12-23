from django.db import models

# Create your models here.

class Categoria (models.Model):

    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre

class Producto (models.Model):
    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=50)
    descripcion = models.TextField(null=True, blank=True)

    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos') #ForeIngKey es un dato relacional, y decimos que este dato se va a relacionar con la tabla Categoria
    #el on_delete es una regla de eliminar, aquí nos dice que es en cascada pero tenemos más opciones(google it) 
    #cascada elimina en secuencia,
    #protect, si x tiene alguna relacion le impide borrar
    #restrict, no se puede eliminar
    #set_null, no haga nada, elimine y ya

    def __str__(self):
            return self.nombre

    