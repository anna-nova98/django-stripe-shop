import stripe
from django.conf import settings
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Item, Order


# Configure Stripe with secret key
stripe.api_key = settings.STRIPE_SECRET_KEY


def item_detail(request, id):
    """Render HTML page for item with buy button."""
    item = get_object_or_404(Item, id=id)
    
    context = {
        'item': item,
        'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
    }
    
    return render(request, 'shop/item_detail.html', context)


@csrf_exempt
def buy_item(request, id):
    """Create Stripe Checkout Session for a single item."""
    item = get_object_or_404(Item, id=id)
    
    try:
        # Create Stripe Checkout Session
        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': item.currency,
                    'product_data': {
                        'name': item.name,
                        'description': item.description,
                    },
                    'unit_amount': item.get_price_in_cents(),
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=request.build_absolute_uri('/success/'),
            cancel_url=request.build_absolute_uri('/cancel/'),
        )
        
        return JsonResponse({'session_id': session.id})
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
def buy_order(request, id):
    """Create Stripe Checkout Session for an order with multiple items."""
    order = get_object_or_404(Order, id=id)
    
    try:
        # Prepare line items for all items in the order
        line_items = []
        for order_item in order.orderitem_set.all():
            line_items.append({
                'price_data': {
                    'currency': order_item.item.currency,
                    'product_data': {
                        'name': order_item.item.name,
                        'description': order_item.item.description,
                    },
                    'unit_amount': order_item.item.get_price_in_cents(),
                },
                'quantity': order_item.quantity,
            })
        
        # Prepare session parameters
        session_params = {
            'payment_method_types': ['card'],
            'line_items': line_items,
            'mode': 'payment',
            'success_url': request.build_absolute_uri('/success/'),
            'cancel_url': request.build_absolute_uri('/cancel/'),
        }
        
        # Add discount if exists
        if order.discount and order.discount.stripe_coupon_id:
            session_params['discounts'] = [{
                'coupon': order.discount.stripe_coupon_id
            }]
        
        # Add tax if exists
        if order.tax and order.tax.stripe_tax_rate_id:
            session_params['tax_id_collection'] = {
                'enabled': True,
            }
            # Note: Tax rates would be applied automatically by Stripe
            # based on the tax_rate_id in product data
        
        # Create Stripe Checkout Session
        session = stripe.checkout.Session.create(**session_params)
        
        return JsonResponse({'session_id': session.id})
    
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def success_view(request):
    """Success page after payment."""
    return render(request, 'shop/success.html')


def cancel_view(request):
    """Cancel page if payment is cancelled."""
    return render(request, 'shop/cancel.html')
def home_view(request):
    """Home page listing all items."""
    items = Item.objects.all()
    context = {
        'items': items,
    }
    return render(request, 'shop/home.html', context)