"""
Django settings for projeto project.
"""

import os  # <--- Adicionado para ler variáveis de ambiente
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
# Em produção real, o ideal é ler isso de uma variável de ambiente também
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-gputwlt9s$bo^u$^wx_d4+3#*8@p79efvm5l6h%y7qj6_l-0*9')

# SECURITY WARNING: don't run with debug turned on in production!
# Se estiver no Fly, DEBUG vira False. Localmente pode ser True se quiser.
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = ["*"]

# Necessário para o Login funcionar no Fly.io (https)
CSRF_TRUSTED_ORIGINS = ["https://fatecconnect.fly.dev"]

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware', # <--- RECOMENDADO: Instale 'whitenoise' para servir CSS em produção
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'projeto.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'projeto.wsgi.application'

# Database
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

# Lógica para alternar entre Local e Produção
MONGO_URI = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/')

DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'db_fateconnect',
        'ENFORCE_SCHEMA': False,
        'CLIENT': {
            'host': MONGO_URI, # <--- Pega a string correta dependendo de onde está rodando
        }
    }
}

AUTH_USER_MODEL = 'app.Usuario'

# URLs de autenticação
LOGIN_URL = '/login/'
LOGOUT_REDIRECT_URL = '/home/'

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'app' / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Configuração simples para servir estáticos se não tiver whitenoise (mas whitenoise é melhor)
# if not DEBUG:
#    STATICFILES_STORAGE = 'django.contrib.staticfiles.storage.StaticFilesStorage'

# Media files (Uploaded content)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'