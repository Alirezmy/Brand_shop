from django.urls import path
from order.views import CheckOut, PaymentFailed, PaymentSucceed

urlpatterns = [
    path('chek/', CheckOut.as_view()),
    path('failed/<int:payment_id>/', PaymentFailed.as_view()),
    path('succeed/<int:payment_id>/', PaymentSucceed.as_view()),

]