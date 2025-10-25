from .base import *

DEBUG = True

# Override security settings for local development
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
SECURE_HSTS_SECONDS = 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False

# Allow all origins for CORS in development
CORS_ALLOW_ALL_ORIGINS = True

# CSRF trusted origins for local development
CSRF_TRUSTED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

# Disable HTTPS enforcement for development
os.environ['HTTPS'] = ''

# Exempt API endpoints from CSRF for development (since we're using JWT)
# This is acceptable for development since we're using token-based authentication
MIDDLEWARE = [m for m in MIDDLEWARE if m != "django.middleware.csrf.CsrfViewMiddleware"]
