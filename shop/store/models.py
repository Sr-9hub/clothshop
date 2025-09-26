from django.db import models

# Create your models here.

class Store(models.Model):
    name = models.CharField(max_length=50)
    owner_name = models.CharField(max_length=50) #one to one beshe ba customuser
    phone_number = models.CharField(max_length=11)

    def __str__(self):
        return self.name
    

class Clothing(models.Model):
    Gender_Ch = (
        ('m', 'male'),
        ('f', 'female')
    )
    stor = models.ForeignKey(Store, on_delete=models.CASCADE, related_name='clothes')
    title = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=Gender_Ch)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    discount_percent = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="clothes/", blank=True, null=True)

    @property
    def final_price(self):
        if self.discount_percent > 0:
            return self.price * (100 - self.discount_percent) / 100
        return self.price
    
    def __ste__(self):
        return self.title