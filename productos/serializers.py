from rest_framework import serializers
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'stock', 'categoria']
        read_only_fields = ['id', 'created_at', 'updated_at']

        


#id , nombre, precio, stock, categoria