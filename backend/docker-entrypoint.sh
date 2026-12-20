#!/bin/sh
set -e
python manage.py migrate --noinput
python manage.py seed_content
python manage.py collectstatic --noinput
if [ -n "$DJANGO_SUPERUSER_USERNAME" ] && [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
  python manage.py createsuperuser --noinput 2>/dev/null || true
fi
exec uvicorn config.asgi:application --host 0.0.0.0 --port 8000
