from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from users.serializer import UserRegisterSerializer, UserLoginSerializer
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class UserRegister(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserRegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'successfully registered'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserLogin(APIView):
    permission_classes = []
    authentication_classes = []

    def post(self, request):
        serializer = UserLoginSerializer(data=request.data)
        if serializer.is_valid():
            phone_number = serializer.validated_data['phone_number']
            password = serializer.validated_data['password']
            user = authenticate(username=phone_number, password=password)
            if user is not None:
                refresh = RefreshToken.for_user(user)
                return Response({"massage": " successfully logged in", "access": str(refresh.access_token), "refresh": str(refresh)}, status=status.HTTP_200_OK )
            return Response({"error": "password or phone_number is invalid"}, status=status.HTTP_400_BAD_REQUEST)
        return Response({"mes": "invalid request"}, status=status.HTTP_400_BAD_REQUEST)