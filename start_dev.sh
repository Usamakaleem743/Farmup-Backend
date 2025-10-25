#!/bin/bash
# Start Django development server with proper settings

cd "$(dirname "$0")"
source venv/bin/activate
export DJANGO_SETTINGS_MODULE=config.settings.dev
python manage.py runserver



