from rest_framework import serializers
from .models import Product, Customer
from .models import User,Profile, Electronics,Books,Toys, Grocery,Garments
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Product
        fields = '__all__'

class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields ='__all__'


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password']
        )
        return user



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields='__all__'


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model=Profile
        fields='__all__'


class ElectronicsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Electronics
        fields='__all__'

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Books
        fields='__all__'


class ToySerializer(serializers.ModelSerializer):
    class Meta:
        model=Toys
        fields='__all__'

class GrocerySerializer(serializers.ModelSerializer):
    class Meta:
        model=Grocery
        fields='__all__'


class Garmentserializer(serializers.ModelSerializer):
    class Meta:
        model=Garments
        fields='__all__'


