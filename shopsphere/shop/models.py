from django.db import models

# Create your models here.
class Category(models.Model):
    def __str__(self):
        return self.name
    name= models.CharField(max_length=200)
    slug= models.SlugField(max_length=200)
  


class Product(models.Model):
    def __str__(self):
             return self.name
    name= models.CharField(max_length=200)
    slug= models.SlugField(max_length=200,unique=True)
      
    description= models.TextField()
    price= models.DecimalField(max_digits=200,decimal_places=2)
    stock=models.PositiveIntegerField(default=0)
    image=models.ImageField(upload_to="products")
    availability=models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    category =models.ForeignKey(Category,on_delete=models.CASCADE,related_name="products")
    

from django.contrib.auth.models import User


class Review(models.Model):
    product = models.ForeignKey(Product, related_name='reviews', on_delete=models.CASCADE)
    user = models.ForeignKey(User, related_name='reviews', on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']

    def __str__(self):
        return f"{self.user} – {self.product} ({self.rating})"
