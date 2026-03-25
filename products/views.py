from rest_framework import viewsets, generics
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Product, Category, ProductImage, ProductReview
from .serializers import ProductSerializer, CategorySerializer, ProductImageSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
    
#HAD TO SWITCH TO GENERIC VIEWS BECAUSE OF ISSUES WITH DJANGO FILTERS AND VIEWSETS

class ProductList(generics.ListCreateAPIView):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['name', 'description', 'category__name']

class ProductDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class ProductReviewList(generics.ListCreateAPIView):
    queryset = ProductReview.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [SearchFilter]
    search_fields = ['product__name', 'user__username', 'comment']
