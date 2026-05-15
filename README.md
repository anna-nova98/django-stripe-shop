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

## Deployment

### Heroku Deployment

1. Install Heroku CLI and login:
   ```bash
   heroku login
   heroku create your-app-name
   ```

2. Set up environment variables:
   ```bash
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set STRIPE_PUBLISHABLE_KEY=pk_test_your_key
   heroku config:set STRIPE_SECRET_KEY=sk_test_your_key
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```

3. Deploy to Heroku:
   ```bash
   git push heroku master
   heroku run python manage.py migrate
   heroku run python manage.py createsuperuser
   ```

4. Open the application:
   ```bash
   heroku open
   ```

### Docker Deployment to Cloud

1. Build and push Docker image:
   ```bash
   docker build -t your-username/django-stripe-shop .
   docker push your-username/django-stripe-shop
   ```

2. Deploy to AWS ECS, Google Cloud Run, or Azure Container Instances using the Docker image.

### Traditional VPS Deployment

1. Set up server with Nginx + Gunicorn:
   ```bash
   # Install dependencies
   sudo apt update
   sudo apt install python3-pip python3-venv nginx postgresql

   # Create virtual environment
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

   # Configure Gunicorn service
   sudo cp deployment/gunicorn.service /etc/systemd/system/
   sudo systemctl start gunicorn
   sudo systemctl enable gunicorn

   # Configure Nginx
   sudo cp deployment/nginx.conf /etc/nginx/sites-available/django-stripe-shop
   sudo ln -s /etc/nginx/sites-available/django-stripe-shop /etc/nginx/sites-enabled
   sudo nginx -t
   sudo systemctl restart nginx
   ```

## Testing Payment Flow

1. Navigate to an item page (e.g., `/item/1`)
2. Click "Buy Now" button
3. You'll be redirected to Stripe Checkout
4. Use test card: `4242 4242 4242 4242`
5. Fill test details:
   - Email: any email
   - Card expiry: any future date
   - CVC: any 3 digits
   - Name: any name
   - ZIP: any 5 digits

6. Complete payment to test the full flow

## API Documentation

### Endpoints

| Method | Endpoint | Description | Response |
|--------|----------|-------------|----------|
| GET | `/` | Home page with all items | HTML |
| GET | `/item/{id}` | Item details page | HTML |
| GET | `/buy/{id}` | Get Stripe Session ID for item | JSON: `{"session_id": "..."}` |
| GET | `/order/{id}/buy` | Get Stripe Session ID for order | JSON: `{"session_id": "..."}` |
| GET | `/success` | Payment success page | HTML |
| GET | `/cancel` | Payment cancelled page | HTML |
| GET | `/admin/` | Django admin panel | HTML |

### JSON Response Examples

**Success response from `/buy/{id}`:**
```json
{
  "session_id": "cs_test_a1b2c3d4e5f6g7h8i9j0"
}
```

**Error response:**
```json
{
  "error": "Invalid API Key provided"
}
```

## Project Structure Details

### Models

1. **Item**: Products for sale
   - `name`: Product name
   - `description`: Product description
   - `price`: Price in dollars/euros
   - `currency`: Currency code (usd, eur)

2. **Order**: Collection of items
   - `items`: Many-to-many relationship with Item through OrderItem
   - `discount`: Optional discount applied
   - `tax`: Optional tax applied

3. **Discount**: Percentage discount
   - `name`: Discount name
   - `percent_off`: Discount percentage
   - `stripe_coupon_id`: Stripe coupon ID

4. **Tax**: Tax rate
   - `name`: Tax name
   - `percentage`: Tax percentage
   - `stripe_tax_rate_id`: Stripe tax rate ID
   - `inclusive`: Whether tax is inclusive

### Views

- `item_detail()`: Renders item page with Stripe.js
- `buy_item()`: Creates Stripe Checkout Session for single item
- `buy_order()`: Creates Stripe Checkout Session for order
- `home_view()`: Lists all items
- `success_view()`: Payment success page
- `cancel_view()`: Payment cancelled page

## Troubleshooting

### Common Issues

1. **Stripe API Key errors**: Ensure `.env` file has correct Stripe keys
2. **Database errors**: Run `python manage.py migrate`
3. **Static files not loading**: Run `python manage.py collectstatic`
4. **Admin panel not accessible**: Create superuser with `python manage.py createsuperuser`

### Stripe Test Cards

- Success: `4242 4242 4242 4242`
- Requires authentication: `4000 0025 0000 3155`
- Decline: `4000 0000 0000 0002`

## Support

For issues with this project:
1. Check the troubleshooting section above
2. Verify Stripe API keys are correct
3. Ensure all dependencies are installed
4. Check Django logs for errors

## License

This project is created for educational purposes and test assignment evaluation.