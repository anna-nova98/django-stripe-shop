# Django Stripe Shop

A Django-based e-commerce application with Stripe payment integration for test assignment.

## Features

- **Item Model**: Django model with name, description, price, and currency fields
- **API Endpoints**:
  - `GET /item/{id}`: HTML page with item details and buy button
  - `GET /buy/{id}`: Returns Stripe Session ID for payment
- **Stripe Integration**: Full Stripe Checkout integration with test mode
- **Bonus Features**:
  - Docker support
  - Environment variables configuration
  - Django Admin panel for model management
  - Order model for multiple items
  - Discount and Tax models
  - Multi-currency support (USD, EUR)
  - Success/Cancel pages

## Requirements

- Python 3.8+
- Django 6.0+
- Stripe Python library
- Stripe account (test mode)

## Installation

### Local Development

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd django-stripe-shop
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your Stripe API keys
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Create superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

7. Run development server:
   ```bash
   python manage.py runserver
   ```

8. Access the application:
   - Home page: http://localhost:8000
   - Admin panel: http://localhost:8000/admin
   - Item page: http://localhost:8000/item/1

### Docker Deployment

1. Build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```

2. Access the application at http://localhost:8000

## Stripe Configuration

1. Create a Stripe account at https://stripe.com
2. Get your test API keys from Stripe Dashboard
3. Update `.env` file:
   ```
   STRIPE_PUBLISHABLE_KEY=pk_test_your_publishable_key_here
   STRIPE_SECRET_KEY=sk_test_your_secret_key_here
   ```

## Usage

### Adding Items

1. Go to Django Admin panel: http://localhost:8000/admin
2. Login with superuser credentials
3. Add items through the "Items" section

### Testing Payments

1. Navigate to an item page (e.g., http://localhost:8000/item/1)
2. Click "Buy Now" button
3. You'll be redirected to Stripe Checkout test page
4. Use Stripe test card: `4242 4242 4242 4242`
5. Fill other test details (any email, future expiry date, any CVC)
6. Complete payment to test the flow

### API Endpoints

- `GET /`: Home page listing all items
- `GET /item/{id}`: Item details page with buy button
- `GET /buy/{id}`: Returns JSON with Stripe Session ID
- `GET /order/{id}/buy`: Returns JSON with Stripe Session ID for order
- `GET /success`: Payment success page
- `GET /cancel`: Payment cancellation page

## Project Structure

```
django-stripe-shop/
├── shop/                    # Main application
│   ├── models.py           # Database models (Item, Order, Discount, Tax)
│   ├── views.py            # View functions
│   ├── urls.py             # URL routing
│   ├── admin.py            # Django admin configuration
│   └── templates/shop/     # HTML templates
├── stripe_project/         # Django project settings
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker configuration
├── docker-compose.yml    # Docker Compose configuration
├── .env                  # Environment variables
├── .env.example          # Environment variables template
└── README.md            # This file
```

## Bonus Features Implemented

1. **Docker Support**: Full Docker and Docker Compose configuration
2. **Environment Variables**: Secure configuration using `.env` file
3. **Django Admin**: Full admin panel for all models
4. **Order Model**: Support for multiple items in a single order
5. **Discount & Tax Models**: Support for discounts and taxes in Stripe Checkout
6. **Multi-currency**: Support for USD and EUR with currency field
7. **Deployment Ready**: Static files collection and production settings

## Testing with Stripe

Use these test card numbers in Stripe Checkout:

- Success: `4242 4242 4242 4242`
- Requires authentication: `4000 0025 0000 3155`
- Decline: `4000 0000 0000 0002`

## License

This project is for educational and testing purposes only.

## Acknowledgments

- [Stripe Documentation](https://stripe.com/docs)
- [Django Documentation](https://docs.djangoproject.com/)
- Test assignment requirements