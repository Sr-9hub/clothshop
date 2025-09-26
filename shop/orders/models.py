from django.db import models
from users.models import CustomUser
from store.models import Clothing
# Create your models here.


class Customer(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
class Cart(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='cart')
    
    def __str__(self):
        return f"Cart of {self.customer.name}"
    
    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())
    

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    clothing = models.ForeignKey(Clothing, on_delete=models.CASCADE)
    quantity =models.PositiveIntegerField(default=1)

    @property
    def total_price(self):
        return self.clothing.final_price * self.quantity
    
    def __str__(self):
        return f"self.quantity x {self.clothing.title}"