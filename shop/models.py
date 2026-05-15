from django.db import models


class Item(models.Model):
    """Model for items that can be purchased."""
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='usd', choices=[
        ('usd', 'US Dollar'),
        ('eur', 'Euro'),
    ])
    
    def __str__(self):
        return self.name
    
    def get_price_in_cents(self):
        """Convert price to cents for Stripe API."""
        return int(self.price * 100)


class Discount(models.Model):
    """Model for discounts that can be applied to orders."""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    percent_off = models.DecimalField(max_digits=5, decimal_places=2)
    stripe_coupon_id = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return f"{self.name} ({self.percent_off}%)"


class Tax(models.Model):
    """Model for taxes that can be applied to orders."""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    percentage = models.DecimalField(max_digits=5, decimal_places=2)
    stripe_tax_rate_id = models.CharField(max_length=100, blank=True)
    inclusive = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} ({self.percentage}%)"


class Order(models.Model):
    """Model for orders that can contain multiple items."""
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    items = models.ManyToManyField(Item, through='OrderItem')
    discount = models.ForeignKey(Discount, on_delete=models.SET_NULL, null=True, blank=True)
    tax = models.ForeignKey(Tax, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"Order #{self.id}"
    
    def get_total_price(self):
        """Calculate total price of all items in the order."""
        total = sum(item.item.price * item.quantity for item in self.orderitem_set.all())
        return total
    
    def get_total_price_in_cents(self):
        """Convert total price to cents for Stripe API."""
        return int(self.get_total_price() * 100)


class OrderItem(models.Model):
    """Intermediate model for items in an order with quantity."""
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return f"{self.quantity} x {self.item.name}"