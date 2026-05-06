import os
import django
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chatwave.settings') # Tell Django which settings file to use
django.setup()

from channels.routing import ProtocolTypeRouter, URLRouter # Import tools for handling different types of connections
from channels.auth import AuthMiddlewareStack # AuthMiddlewareStack makes the logged-in user available in WebSocket connections
import chat.routing # Our WebSocket URL patterns

application = ProtocolTypeRouter({  #is the ASGI application ,the entry point for ALL connections
    'http': get_asgi_application(), # Regular HTTP requests (visiting a URL in browser) → handled by Django normally
    'websocket': AuthMiddlewareStack( # AuthMiddlewareStack → ensures the user is authenticated
        URLRouter( ## URLRouter → matches the WebSocket URL to the right consumer
            chat.routing.websocket_urlpatterns # Our WebSocket URL list
        )
    ),
})