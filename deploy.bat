@echo off
echo 🚀 Django Stripe Shop Deployment Script (Windows)
echo =================================================

REM Check Python version
echo Checking Python version...
python --version
if errorlevel 1 (
    echo Error: Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt

REM Check environment file
if not exist ".env" (
    echo ⚠️  Warning: .env file not found!
    echo Copying .env.example to .env...
    copy .env.example .env
    echo Please update .env file with your Stripe API keys and other settings
    pause
    exit /b 1
)

REM Run migrations
echo Running database migrations...
python manage.py migrate

REM Create superuser if not exists
echo Checking for superuser...
python -c "
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stripe_project.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print('Superuser created: admin/admin123')
else:
    print('Superuser already exists')
"

REM Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput

REM Create sample data if no items exist
echo Checking for sample data...
python -c "
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'stripe_project.settings')
import django
django.setup()
from shop.models import Item
if Item.objects.count() == 0:
    print('No items found. Run create_sample_data.py to add sample items')
else:
    print(f'Found {Item.objects.count()} items in database')
"

echo.
echo ✅ Deployment preparation complete!
echo.
echo To start the development server:
echo   python manage.py runserver
echo.
echo To start with Gunicorn (production):
echo   gunicorn --bind 0.0.0.0:8000 stripe_project.wsgi:application
echo.
echo Application URLs:
echo   Home page: http://localhost:8000
echo   Admin panel: http://localhost:8000/admin
echo   Username: admin
echo   Password: admin123
echo.
echo For Docker deployment:
echo   docker-compose up --build
pause