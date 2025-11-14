#!/bin/sh
# entrypoint for docker-compose
python manage.py migrate --noinput
# collectstatic if needed
# python manage.py collectstatic --noinput
exec "$@"
