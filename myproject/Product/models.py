from django.db import models

# Create your models here.
class Product(models.Model):
    pro_name=models.CharField(max_length=90)
    pro_category=models.CharField(max_length=90)
    prod_vendor=models.CharField(max_length=90)
    prod_mfg_date=models.DateTimeField()
 
class Customer(models.Model):
    Cust_name=models.CharField(max_length=90)
    Cust_email=models.CharField(max_length=90)
    Cust_address=models.CharField(max_length=90)
    Cust_phone=models.CharField(max_length=12)



class User(models.Model):
    user_name = models.CharField(max_length=30)
    user_email = models.CharField(max_length=30)

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')
    description =models.CharField(max_length=30)

class Electronics(models.Model):
    Electronics_name = models.CharField(max_length=30)

class Books(models.Model):
    Books_Name=models.CharField(max_length=30)

class Toys(models.Model):
    Toys_Name=models.CharField(max_length=30)

class Grocery(models.Model):
    Grocery_Name=models.CharField(max_length=30)

class Garments(models.Model):
    Clothing_type =models.CharField(max_length=30)