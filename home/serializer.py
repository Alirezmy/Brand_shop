from rest_framework import serializers
from products.models import Product, Category

class HomeProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"

class HomeCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"