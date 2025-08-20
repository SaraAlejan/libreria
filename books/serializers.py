from rest_framework import serializers
from .models import Book

class BookSerializer (serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'titulo', 'autor', 'anio']

def validate(self, data):
    if not data.get('titulo') or not data.get('autor') or not data.get('anio'):
        raise serializers.ValidationError("todos los campos son obligatorios")
    if data['anio'] <= 0:
        raise serializers.ValidationError("el año debe ser un numero positivo")
    return data 

