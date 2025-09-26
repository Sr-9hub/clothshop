# from django.shortcuts import render
from rest_framework import viewsets
from .models import Store, Clothing
from .serializers import StoreSerializer, ClothingSerializre
# Create your views here.

class StoreViewset(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer

class ClothingViewset(viewsets.ModelViewSet):
    queryset = Clothing.objects.all()
    serializer_class = ClothingSerializre
