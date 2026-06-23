from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(null=True, blank = True)

    def __str__(self):
        return self.name


class Product(models.Model):
    title =models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    description = models.TextField()
    slug = models.SlugField(null=True, blank = True)
    image = models.ImageField(upload_to="products", null= True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null = True, blank = True)

    def __str__(self):
        return self.title
    


