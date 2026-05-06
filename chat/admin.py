from django.contrib import admin
from .models import Room, Message

# Decorator that registers Room model with the admin panel
@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    # Shows these columns on the admin list page
    list_display = ['name', 'description', 'created_at']

# Decorator that registers Message model with the admin panel
@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    # Shows these columns on the admin list page
    list_display = ['user', 'room', 'content', 'timestamp']