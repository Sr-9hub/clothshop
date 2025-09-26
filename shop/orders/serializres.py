from rest_framework import serializers
from .models import Customer, Cart, CartItem
from store.serializers import ClothingSerializre

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = '__all__'

class CartItemSerializre(serializers.ModelSerializer):
    clothing = ClothingSerializre(read_only=True)
    clothing_id = serializers.PrimaryKeyRelatedField(
        queryset = ClothingSerializre.Meta.model.objects.all(),
        source = 'clothing',
        write_only=True
    )

    class Meta:
        model = CartItem
        fields = ["id", "clothing", "clothing_id", "quantity", "total_price"]


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializre(many=True, read_only=True)
    total_price = serializers.ReadOnlyField()

    class Meta:
        model = Cart
        fields = ['id', 'customer', 'items', 'total_price']