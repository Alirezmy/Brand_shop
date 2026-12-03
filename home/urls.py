from django.urls import path
from home.views import CategoryListView, CategotyProductListView, SearchProductView


urlpatterns = [
    path('category/', CategoryListView.as_view()),
    path('products_category/', CategotyProductListView.as_view()),
    path('search/', SearchProductView.as_view()),
]