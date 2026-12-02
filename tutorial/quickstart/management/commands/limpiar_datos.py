# quickstart/management/commands/limpiar_datos.py
from django.core.management.base import BaseCommand
from tutorial.quickstart.models import Carrera, Materia, Alumno, Inscripcion

class Command(BaseCommand):
    help = 'Elimina todos los datos de Carrera, Materia, Alumno e Inscripcion'

    def add_arguments(self, parser):
        parser.add_argument(
            '--yes',
            action='store_true',
            help='Omite la confirmación manual',
        )

    def handle(self, *args, **options):
        if not options['yes']:
            confirmacion = input(
                '⚠️  Esto borrará TODOS los datos de Carrera, Materia, '
                'Alumno e Inscripcion. ¿Continuar? (escribe "si" para confirmar): '
            )
            if confirmacion.lower() != 'si':
                self.stdout.write(self.style.WARNING('Operación cancelada.'))
                return

        # Orden importa por las FK, aunque con CASCADE no sería estrictamente
        # necesario, es más explícito y evita sorpresas
        inscripciones, _ = Inscripcion.objects.all().delete()
        alumnos, _ = Alumno.objects.all().delete()
        materias, _ = Materia.objects.all().delete()
        carreras, _ = Carrera.objects.all().delete()

        self.stdout.write(self.style.SUCCESS('Datos eliminados correctamente.'))