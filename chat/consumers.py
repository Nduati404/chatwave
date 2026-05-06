import json  # convert data between Python and text (used for sending messages)

from channels.generic.websocket import AsyncWebsocketConsumer  # base class for WebSocket handling

from channels.db import database_sync_to_async  # lets async code use database safely

from .models import Room, Message  # import your models


online_users = {}  # dictionary to store online users in each room


class ChatConsumer(AsyncWebsocketConsumer):  # class that handles chat connection

    async def connect(self):  # runs when user connects

        self.room_name = self.scope['url_route']['kwargs']['room_name']  # get room name from URL

        self.room_group_name = f'chat_{self.room_name}'  # create group name like "chat_general"

        self.user = self.scope['user']  # get logged-in user

        await self.channel_layer.group_add(  # add this user to the room group
            self.room_group_name,
            self.channel_name
        )

        if self.room_name not in online_users:  # check if room exists in dictionary
            online_users[self.room_name] = set()  # create empty set if not

        online_users[self.room_name].add(self.user.username)  # add username to set

        await self.accept()  # accept the connection

        await self.channel_layer.group_send(  # notify everyone someone joined
            self.room_group_name,
            {
                'type': 'user_update',  # will call user_update method
                'online_users': list(online_users[self.room_name]),  # send updated users
            }
        )


    async def disconnect(self, close_code):  # runs when user leaves

        if self.room_name in online_users:  # check if room exists
            online_users[self.room_name].discard(self.user.username)  # remove user safely

        await self.channel_layer.group_send(  # notify everyone someone left
            self.room_group_name,
            {
                'type': 'user_update',
                'online_users': list(online_users.get(self.room_name, [])),  # safe get
            }
        )

        await self.channel_layer.group_discard(  # remove connection from group
            self.room_group_name,
            self.channel_name
        )


    async def receive(self, text_data):  # runs when user sends message

        data = json.loads(text_data)  # convert text to Python dictionary

        message = data['message']  # get message text

        username = self.user.username  # get sender name

        await self.save_message(self.room_name, self.user, message)  # save message to database

        await self.channel_layer.group_send(  # send message to everyone
            self.room_group_name,
            {
                'type': 'chat_message',  # will call chat_message method
                'message': message,
                'username': username,
            }
        )


    async def chat_message(self, event):  # receives message from group

        await self.send(text_data=json.dumps({  # send message to browser
            'type': 'message',
            'message': event['message'],
            'username': event['username'],
        }))


    async def user_update(self, event):  # receives online user updates

        await self.send(text_data=json.dumps({  # send updated user list to browser
            'type': 'user_update',
            'online_users': event['online_users'],
        }))


    @database_sync_to_async  # allows database code in async environment
    def save_message(self, room_name, user, content):  # function to save message

        room = Room.objects.get(name=room_name)  # find the room in database

        Message.objects.create(room=room, user=user, content=content)  # create and save message