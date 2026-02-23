import pandas as pd
import os
import django
import random
import time
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE','myproject.settings')
django.setup()


from Product.models import Product

excel_file_path = "Product.xlsx"
vendor = ['Nestle','MGG','Kirkland','PTP']

while True:
    df = pd.read_excel(excel_file_path)

    products = []

    for _, row in df.iterrows():
        products.append(Product(
            pro_name=row['Product_Name'],
            pro_category=row['Product_Category'],   
            prod_vendor=random.choice(vendor), 
            prod_mfg_date=timezone.now()
        ))


    if products:
            Product.objects.bulk_create(products, batch_size=10)
            print(f"{len(products)} records inserted at {timezone.now()}")

       
    time.sleep(5)