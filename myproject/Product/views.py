from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Product,Customer, User, Profile,Electronics,Books,Toys,Grocery, Garments
from .serializers import ProductSerializer, CustomerSerializer, UserSerializer, ProfileSerializer,ElectronicsSerializer,BookSerializer,ToySerializer,GrocerySerializer, Garmentserializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, status
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from .serializers import RegisterSerializer
from rest_framework_simplejwt.tokens import RefreshToken

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.all()
    serializer_class = CustomerSerializer


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        user = User.objects.get(username=response.data['username'])
        refresh = RefreshToken.for_user(user)
        return Response({
            'message': 'User registered successfully.',
            'user': {
                'username': user.username,
                'email': user.email,
            },
        })

class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)

        if user is not None:
            refresh = RefreshToken.for_user(user)
            return Response({
                'message': 'Login successful',
                'user': {
                    'username': user.username,
                    'email': user.email,
                },
                'token': {
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                }
            })
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_400_BAD_REQUEST)
    

class ProductView(APIView):
    def get(self, request, *args, **kwargs):
        product_item= Product.objects.all()
        serializer = ProductSerializer(product_item, many=True)
        return Response(serializer.data)
    
    def post(self, request, *args, **kwargs):
        serializer = ProductSerializer(data = request.data)
        if serializer.isvalid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)





class UserViewSet(ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer


class ProfileViewSet(ModelViewSet):
    queryset=Profile.objects.all()
    serializer_class=ProfileSerializer


class ElectronicViewSet(ModelViewSet):
    queryset=Electronics.objects.all()
    serializer_class=ElectronicsSerializer


class BookViewSet(ModelViewSet):
    queryset=Books.objects.all()
    serializer_class=BookSerializer


class ToyViewSet(ModelViewSet):
    queryset=Toys.objects.all()
    serializer_class=ToySerializer


class GroceryViewSet(ModelViewSet):
    queryset=Grocery.objects.all()
    serializer_class=GrocerySerializer


class GarmentsViewset(ModelViewSet):
    queryset=Garments.objects.all()
    serializer_class=Garmentserializer
    
    
    