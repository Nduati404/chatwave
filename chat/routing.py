from django.urls import re_path # re_path allows URL patterns using regular expressions
from . import consumers # Import our WebSocket handler

websocket_urlpatterns = [  # List of WebSocket URL patterns (like urls.py but for WebSockets)
    re_path(r'ws/chat/(?P<room_name>\w+)/$', consumers.ChatConsumer.as_asgi()),
]