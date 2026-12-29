web: python manage.py collectstatic --noinput && python manage.py migrate --noinput && gunicorn dsa_visualizer.wsgi:application --bind 0.0.0.0:$PORT
