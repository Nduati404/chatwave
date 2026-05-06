from django.db import models  # Import Djangobuilt-in tools for creating database tables
from django.contrib.auth.models import User # Import Django built-in User model (handles username, password, etc.)
                                            
class Room(models.Model):   #This class creates a "Room" table in the database
    name = models.CharField(max_length=100, unique=True) # Each room has a name, max 100 characters, and must be unique (no duplicates)
    description = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):  #controls how a Room object is displayed as text
        return self.name

class Message(models.Model):
    # this class creates a "Message" table in the database
    # ForeignKey means "each message belongs to one room"
    # on_delete=models.CASCADE means if a room is deleted, all its messages are deleted too
    # related_name='messages' lets us do room.messages.all() to get all messages in a room
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='messages')#
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()  # The actual text content of the message — TextField has no max length limit
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username}: {self.content[:50]}'

    class Meta:
        ordering = ['timestamp']  # When you fetch messages, they come back sorted from oldest to newest