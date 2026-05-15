#!/usr/bin/env python
"""
Test script to verify the Django Stripe Shop application.
"""
import os
import sys
import django

# Add project to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stripe_project.settings')
django.setup()

from shop.models import Item, Order, Discount, Tax, OrderItem

def test_application():
    print("=" * 60)
    print("Testing Django Stripe Shop Application")
    print("=" * 60)
    
    # Test 1: Check database models
    print("\n1. Checking database models...")
    items_count = Item.objects.count()
    orders_count = Order.objects.count()
    discounts_count = Discount.objects.count()
    taxes_count = Tax.objects.count()
    
    print(f"   Items in database: {items_count}")
    print(f"   Orders in database: {orders_count}")
    print(f"   Discounts in database: {discounts_count}")
    print(f"   Taxes in database: {taxes_count}")
    
    if items_count > 0:
        print("\n2. Sample items found:")
        for item in Item.objects.all()[:3]:  # Show first 3 items
            print(f"   - {item.name}: ${item.price} ({item.currency})")
    
    # Test 2: Check order calculations
    if orders_count > 0:
        order = Order.objects.first()
        print(f"\n3. Order #{order.id} calculation test:")
        print(f"   Total price: ${order.get_total_price():.2f}")
        print(f"   Price in cents: {order.get_total_price_in_cents()} cents")
    
    # Test 3: Check environment variables
    print("\n4. Environment configuration:")
    from django.conf import settings
    print(f"   DEBUG mode: {settings.DEBUG}")
    print(f"   Stripe Publishable Key configured: {'Yes' if settings.STRIPE_PUBLISHABLE_KEY else 'No (needs setup)'}")
    print(f"   Stripe Secret Key configured: {'Yes' if settings.STRIPE_SECRET_KEY else 'No (needs setup)'}")
    
    # Test 4: Application URLs
    print("\n5. Application URLs (when server is running):")
    print("   Home page: http://localhost:8000/")
    print("   Admin panel: http://localhost:8000/admin/")
    if items_count > 0:
        first_item = Item.objects.first()
        print(f"   Item detail page: http://localhost:8000/item/{first_item.id}/")
        print(f"   Buy endpoint: http://localhost:8000/buy/{first_item.id}/")
    
    # Test 5: Docker configuration
    print("\n6. Docker configuration:")
    dockerfile_exists = os.path.exists("Dockerfile")
    docker_compose_exists = os.path.exists("docker-compose.yml")
    print(f"   Dockerfile: {'Found' if dockerfile_exists else 'Not found'}")
    print(f"   docker-compose.yml: {'Found' if docker_compose_exists else 'Not found'}")
    
    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    issues = []
    
    if items_count == 0:
        issues.append("No items in database. Run 'python create_sample_data.py'")
    
    if not settings.STRIPE_PUBLISHABLE_KEY or "your_publishable_key" in settings.STRIPE_PUBLISHABLE_KEY:
        issues.append("Stripe Publishable Key not configured. Update .env file")
    
    if not settings.STRIPE_SECRET_KEY or "your_secret_key" in settings.STRIPE_SECRET_KEY:
        issues.append("Stripe Secret Key not configured. Update .env file")
    
    if issues:
        print("\nISSUES TO RESOLVE:")
        for i, issue in enumerate(issues, 1):
            print(f"   {i}. {issue}")
    else:
        print("\n✓ All tests passed! Application is ready.")
    
    print("\n" + "=" * 60)
    print("NEXT STEPS:")
    print("=" * 60)
    print("1. Get Stripe API keys from https://dashboard.stripe.com/test/apikeys")
    print("2. Update .env file with your Stripe keys")
    print("3. Start server: python manage.py runserver")
    print("4. Test payment flow with test card: 4242 4242 4242 4242")
    print("5. For Docker: docker-compose up --build")
    
    return len(issues) == 0

if __name__ == '__main__':
    success = test_application()
    sys.exit(0 if success else 1)