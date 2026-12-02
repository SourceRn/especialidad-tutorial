from tutorial.quickstart.models import Carrera, Materia, Alumno, Inscripcion
import random
from decimal import Decimal
from django.core.management.base import BaseCommand
from faker import Faker

fake = Faker('es_MX')

class Command(BaseCommand):
    help = 'Llena la base de datos con información de prueba'

    def add_arguments(self, parser):
        parser.add_argument('--carreras', type=int, default=3)
        parser.add_argument('--materias', type=int, default=5)
        parser.add_argument('--alumnos', type=int, default=20)

    def handle(self, *args, **options):
        self.stdout.write('Borrando datos anteriores...')
        Inscripcion.objects.all().delete()
        Alumno.objects.all().delete()
        Materia.objects.all().delete()
        Carrera.objects.all().delete()

        # Carreras
        nombres_carreras = ['Ing. Sistemas', 'Ing. Industrial', 'Contaduría', 'Arquitectura', 'Ing. Civil']
        carreras = []
        for i in range(options['carreras']):
            carrera = Carrera.objects.create(
                nombre=nombres_carreras[i % len(nombres_carreras)],
                clave=f'CAR{i+1:03d}',
                descripcion=fake.paragraph(nb_sentences=3)
            )
            carreras.append(carrera)
        self.stdout.write(self.style.SUCCESS(f'{len(carreras)} carreras creadas'))

        # Materias
        materias = []
        for i in range(options['materias']):
            materia = Materia.objects.create(
                nombre=fake.job(),  # nombre "random" como placeholder
                clave=f'MAT{i+1:03d}',
                creditos=random.choice([4, 5, 6, 8]),
                carrera=random.choice(carreras)
            )
            materias.append(materia)
        self.stdout.write(self.style.SUCCESS(f'{len(materias)} materias creadas'))

        # Alumnos
        alumnos = []
        for i in range(options['alumnos']):
            alumno = Alumno.objects.create(
                nombre=fake.first_name(),
                apellido_paterno=fake.last_name(),
                apellido_materno=fake.last_name(),
                numero_control=f'{20230000 + i}',
                email=fake.email(),
                carrera=random.choice(carreras)
            )
            alumnos.append(alumno)
        self.stdout.write(self.style.SUCCESS(f'{len(alumnos)} alumnos creados'))

        # Inscripciones (evitando duplicados por unique_together)
        inscripciones_creadas = 0
        for alumno in alumnos:
            materias_del_alumno = random.sample(materias, k=min(3, len(materias)))
            for materia in materias_del_alumno:
                Inscripcion.objects.create(
                    alumno=alumno,
                    materia=materia,
                    calificacion=Decimal(random.randint(60, 100)),
                    ciclo='2025-2026-1'
                )
                inscripciones_creadas += 1
        self.stdout.write(self.style.SUCCESS(f'{inscripciones_creadas} inscripciones creadas'))

        self.stdout.write(self.style.SUCCESS('¡Base de datos poblada con éxito!'))