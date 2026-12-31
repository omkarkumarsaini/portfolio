# My Portfolio

## Run on your laptop
    python -m venv venv
    venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver
Open http://127.0.0.1:8000 (edit content at /admin/).

## Put it online
1. Push this folder to a GitHub repository.
2. Create a free project on neon.tech and copy the connection string.
3. On render.com choose New > Web Service and connect the repository. Select the Free instance.
   - Build command: bash build.sh
   - Start command: gunicorn config.wsgi:application
4. Add these environment variables:
   - DATABASE_URL = the Neon connection string
   - SECRET_KEY = a long random text
   - DJANGO_SUPERUSER_USERNAME = your admin name
   - DJANGO_SUPERUSER_EMAIL = your email
   - DJANGO_SUPERUSER_PASSWORD = a strong password
5. Deploy. After the first successful deploy, remove the three DJANGO_SUPERUSER_ variables.

Never put passwords or the connection string in GitHub.
