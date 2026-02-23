"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Product.views import ProductViewSet, CustomerViewSet, ElectronicViewSet,BookViewSet, ToyViewSet, GroceryViewSet, GarmentsViewset, RegisterView, LoginView

product_list = ProductViewSet.as_view({
    'get': 'list',
    'post': 'create'
    
})

Cutomer_details = CustomerViewSet.as_view({
    'get' : 'list',
    'post' : 'create'
})

Electronic_details = ElectronicViewSet.as_view({'get':'list','post':'create'})

urlpatterns = [
    path('admin/', admin.site.urls),
    path("Product/", product_list, name="product-list"),
    path("Customer/", Cutomer_details, name ="Cutomer_details"),
    path("Electronics/",Electronic_details, name= "Electronics_list"),
    path("Books/", BookViewSet.as_view({'get':'list','post':'create'}), name="Books_list"),
    path("Toys/", ToyViewSet.as_view({'get':'list','post':'create'}), name="Toys_list"),
    path("Grocery/", GroceryViewSet.as_view({'get':'list','post':'create'}), name="Grocery_list"),
    path("Garments/", GarmentsViewset.as_view({'get':'list','post':'create'}), name="Garments_list"),

]
