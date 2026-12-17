from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from order.servises import decrease_product_count, create_checkout, payment_failed, payment_succeed
from order.models import Payment

class CheckOut(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, *args, **kwargs):
        create_checkout(request.user)
        return Response({"massage": "check out is successful"})

class PaymentFailed(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, payment_id, *args, **kwargs):
        payment_failed(payment_id)
        return Response({"massage": "payment failed successfully."})

class PaymentSucceed(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, payment_id, *args, **kwargs):
        payment_succeed(payment_id)
        decrease_product_count(payment_id)
        return Response({"massage": "payment succeed successfully"})

