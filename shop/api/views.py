from django.shortcuts import render
from rest_framework import viewsets
from catalogue.models import Product
from api.selializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
