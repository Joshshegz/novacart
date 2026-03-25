from rest_framework.routers import DefaultRouter
from .views import ProductList, ProductDetail, ProductReviewList
from django.urls import path

# router = DefaultRouter()
# router.register(r'products', ProductViewSet, basename='products')
# router.register(r'categories', CategoryViewSet, basename='categories')
# router.register(r'images', ProductImageViewSet, basename='images')

# urlpatterns = router.urls
urlpatterns = [
    path('products/', ProductList.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetail.as_view(), name='product-detail'),
    path('products/<int:pk>/reviews/', ProductReviewList.as_view(), name='product-review-list'),
]
