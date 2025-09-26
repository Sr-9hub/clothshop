# from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import responses
from .models import Customer, Cart, CartItem
from .serializres import CustomerSerializer, CartSerializer, CartItemSerializre
# Create your views here.

class CustomerViewset(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer

class CartViewset(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CustomerSerializer

    @action(detail=True, methods=["post"])
    def add_item(self, request, pk=None):
        cart = self.get_object()
        serializer = CartItemSerializre(data=request.data)
        if serializer.is_valid():
            serializer.save(cart=cart)
            return responses({"status": 'item added'})
        return responses(serializer.errors, status=400)