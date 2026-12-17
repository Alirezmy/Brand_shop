from django.urls import path
from cart.views import AddToCartView, GetCartItemsView


urlpatterns = [
    path('add/', AddToCartView.as_view()),
    path('get/', GetCartItemsView.as_view()),

]