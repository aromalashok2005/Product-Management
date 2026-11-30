from django.db import models

# Create your models here.

class Product(models.Model):
    product_name=models.CharField(max_length=100)

    product_code=models.CharField(max_length=15)

    CATEGORY_CHOICES = [
        ("electronics","Electronics"),("cloth","Cloth")
    ]

    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES,default="cloth")

    price=models.PositiveIntegerField()

    stock_quantity=models.PositiveIntegerField()

    image=models.ImageField(upload_to="Products",null=True)