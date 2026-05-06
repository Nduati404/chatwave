from django.contrib import admin
from django.urls import path, include



urlpatterns = [  #  → Django's built-in admin panel
               
    
    # '' means include ALL of chat/urls.py at the root level
    # So chat's URLs are available directly (e.g. /lobby/, /room/general/)           

    path('admin/', admin.site.urls),
    path('', include('chat.urls')),
]