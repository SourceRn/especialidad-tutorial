from django.db import models

class Carrera(models.Model):
    nombre = models.CharField(max_length=100)
    clave = models.CharField(max_length=10, unique=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre

class Materia(models.Model):
    nombre = models.CharField(max_length=100)
    clave = models.CharField(max_length=10, unique=True)
    creditos = models.IntegerField()
    carrera = models.ForeignKey(Carrera, on_delete=models.CASCADE, 
                                related_name='materias')

    def __str__(self):
        return self.nombre

class Alumno(models.Model):
    nombre = models.CharField(max_length=100)
    apellido_paterno = models.CharField(max_length=100)
    apellido_materno = models.CharField(max_length=100, blank=True)
    numero_control = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    carrera = models.ForeignKey(Carrera, on_delete=models.SET_NULL,
                                null=True, related_name='alumnos')

    def __str__(self):
        return f'{self.nombre} {self.apellido_paterno} {self.apellido_materno}'


class Inscripcion(models.Model):
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, 
                               related_name='inscripciones')
    materia = models.ForeignKey(Materia, on_delete=models.CASCADE, 
                                related_name='inscripciones')
    fecha_inicio_inscripcion = models.DateField(auto_now_add=True)
    calificacion = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    ciclo = models.CharField(max_length=11)    

    class Meta:
        unique_together = ('alumno', 'materia')

    def __str__(self):
        return f'{self.alumno} - {self.materia}'


class Card(models.Model):
    id = models.IntegerField(primary_key=True) 
    titulo = models.CharField(max_length=100)
    imagen = models.URLField(max_length=200, blank=True) 
    descripcion = models.TextField(max_length=400, blank=True)
    
    def __str__(self):
        return self.title