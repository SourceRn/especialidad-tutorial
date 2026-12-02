from django.contrib.auth.models import Group, User
from rest_framework import serializers
from .models import Carrera, Materia, Alumno, Inscripcion, Card
from django.contrib.auth.password_validation import validate_password
from rest_framework.validators import UniqueValidator
import re


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["url", "username", "email", "groups"]

class MateriaSerializer(serializers.ModelSerializer):
    nombre = serializers.CharField(
        required=True,
        allow_blank=False,
        validators=[
            UniqueValidator(
                queryset=Materia.objects.all(),
                message="Ya existe una materia con este nombre."
            )
        ]
    )

    clave = serializers.CharField(
        required=True,
        allow_blank=False,
        validators=[
            UniqueValidator(
                queryset=Materia.objects.all(),
                message="Esta calve ya esta registrada en el sistema"
            )
        ]
    )

    class Meta:
        model = Materia
        fields = '__all__'


    def validate_clave(self, value):
        patron = r'^[A-Z]{3}\d{3}'
        if not re.match(patron, value): 
            raise serializers.ValidationError(
                "Formato de clave invalido. Debe contener 3 letras mayusculas seguidas de 3 numeros (ej. MAT002)"
            )
        return value

    def validate_creditos(self, value):
        if value < 1 or value > 20:
            raise serializers.ValidationError(
                "La cantidad de creditos no es valida. Debe estar entre 1 y 20"
            )
        return value

class GroupSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Group
        fields = ["url", "name"]

class CarreraSerializer(serializers.ModelSerializer):
    materias = MateriaSerializer(many=True, read_only=True)
    class Meta:
        model = Carrera
        fields = ['id', 'nombre', 'clave', 'descripcion', 'materias']

class AlumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alumno
        fields = '__all__'
        
class InscripcionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inscripcion
        fields = '__all__'

#class CardSerializer(serializers.ModelSerializer):
#    class Meta:
#        model = Card
#        fields = '__all__'

class CardSerializer(serializers.ModelSerializer):
    class Meta:
        model = Card
        fields = ['id', 'titulo', 'imagen', 'descripcion']
        read_only_fields = ['id']

class RegistrarSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True,
        required = True, validators=[validate_password])
    email = serializers.EmailField(required=True)

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError('A user with taht email already exists')
        return value

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError('A user with that username already exists')
        return value
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username = validated_data['username'],
            email = validated_data['email'],
            password = validated_data['password'],
        )
        return user