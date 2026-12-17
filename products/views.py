from products.models import Product
from products.serializers import  ProductSerializer
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAdminUser
from products.pagination import ProductPagination


class ProductListView(generics.ListAPIView):
    permission_classes = [AllowAny]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    pagination_class = ProductPagination



class ProductCreateView(generics.CreateAPIView):
    permission_classes = [IsAdminUser]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer





