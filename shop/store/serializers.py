from rest_framework import serializers
from .models import Store, Clothing

class StoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'


class ClothingSerializre(serializers.ModelSerializer):
    final_price = serializers.ReadOnlyField
    
    class Meta:
        model = Store
        fields = "__all__"