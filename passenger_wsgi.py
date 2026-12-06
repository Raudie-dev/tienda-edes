import os
import sys

# Asegura que el directorio raíz del proyecto esté en el path de Python
sys.path.insert(0, os.path.dirname(__file__))

# Define el módulo de configuración de tu proyecto Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'proyecto.settings')

# Carga la aplicación WSGI real de Django
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()