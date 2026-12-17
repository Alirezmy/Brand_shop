from django.urls import path
from products.views import ProductCreateView, ProductListView


urlpatterns = [
    path('create', ProductCreateView.as_view()),
    path('list', ProductListView.as_view()),

]