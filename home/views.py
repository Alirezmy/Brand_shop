from django.shortcuts import render
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from home.servises import lst_category, lst_category_product, search_item
from products.models import Category


class CategoryListView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        categories = Category.objects.all()
        category_list = lst_category(categories)
        return Response(category_list)

class CategotyProductListView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        categories = Category.objects.all()
        category_products = lst_category_product(categories)
        category_list_product = lst_category_product(category_products)
        return Response(category_list_product)


class SearchProductView(APIView):
    permission_classes = [AllowAny]
    def get(self, request):
        search_items = search_item
        return Response(search_items)
