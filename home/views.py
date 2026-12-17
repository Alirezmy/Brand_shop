from home.serializer import HomeProductSerializer, HomeCategorySerializer
from home.servises import get_category, get_products_by_category, search_products
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response

class CategoryList(APIView):
    def get(self, request):
        category = get_category()
        serializer = HomeCategorySerializer(category, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ProductInCategory(APIView):
    def get(self, request, category_id):
        category = get_products_by_category(category_id=category_id)
        serializer = HomeProductSerializer(category, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class SearchProducts(APIView):
    def get(self, request):
        product_name = request.query_params.get('product_name')
        if not product_name:
            return Response({"error": "product not found"}, status=status.HTTP_400_BAD_REQUEST)
        products = search_products(product_name)
        serializer = HomeProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)