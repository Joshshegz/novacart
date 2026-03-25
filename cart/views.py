from django.shortcuts import render, get_object_or_404
from rest_framework import generics, status
from rest_framework.viewsets import Viewsets 
from rest_framework.response import Response
from .models import Cart
from .serializers import CartSerializer
# Create your views here.

class CartViewset(Viewsets):
    def create(self, request):
        serializer = CartSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        cart = serializer.save(user=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def retrieve(self, request):
        query_set = Cart.objects.prefetch_related('items__product').filter(user=request.user)
        cart = get_object_or_404(query_set, pk=request.user.carts.last().id)
        serializer = CartSerializer(cart)
        return Response(serializer.data)
    
    def destroy(self, request , pk=None):
        query_set = Cart.objects.filter(user=request.user)
        cart = get_object_or_404(query_set, pk=pk)
        cart.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

class CartItemViewset(Viewsets):
    pass
    
    