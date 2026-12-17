from django.urls import path
from home.views import CategoryList, ProductInCategory, SearchProducts
urlpatterns = [
    path('category_lst/', CategoryList.as_view()),
    path('product_in_category/<int:category_id>/', ProductInCategory.as_view()),
    path('search/', SearchProducts.as_view()),

]