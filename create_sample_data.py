#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stripe_project.settings')
django.setup()

from shop.models import Item, Discount, Tax, Order, OrderItem

def create_sample_data():
    # Create sample items
    items = [
        Item(name='Premium Coffee', description='High-quality arabica coffee beans', price=24.99, currency='usd'),
        Item(name='Wireless Headphones', description='Noise-cancelling wireless headphones', price=149.99, currency='usd'),
        Item(name='Programming Book', description='Learn Python programming', price=39.99, currency='usd'),
        Item(name='Designer T-Shirt', description='100% cotton premium t-shirt', price=29.99, currency='eur'),
        Item(name='Smart Watch', description='Fitness tracking smart watch', price=199.99, currency='eur'),
    ]
    
    for item in items:
        item.save()
    
    print(f"Created {len(items)} sample items")
    
    # Create sample discount
    discount = Discount.objects.create(
        name='Summer Sale',
        description='10% off summer sale',
        percent_off=10.00,
        stripe_coupon_id=''
    )
    print(f"Created discount: {discount}")
    
    # Create sample tax
    tax = Tax.objects.create(
        name='VAT',
        description='Value Added Tax',
        percentage=20.00,
        stripe_tax_rate_id='',
        inclusive=False
    )
    print(f"Created tax: {tax}")
    
    # Create sample order with multiple items
    order = Order.objects.create(
        discount=discount,
        tax=tax
    )
    
    # Add items to order
    OrderItem.objects.create(order=order, item=items[0], quantity=2)
    OrderItem.objects.create(order=order, item=items[1], quantity=1)
    
    print(f"Created order #{order.id} with {order.orderitem_set.count()} items")
    print(f"Order total: ${order.get_total_price():.2f}")
    
    print("\nSample data created successfully!")
    print("\nAccess the application at:")
    print("  Home page: http://localhost:8000")
    print("  Admin panel: http://localhost:8000/admin (admin/admin123)")
    print("\nTest items:")
    for i, item in enumerate(Item.objects.all(), 1):
        print(f"  Item {i}: http://localhost:8000/item/{item.id}")

if __name__ == '__main__':
    create_sample_data()