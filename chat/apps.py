from django.apps import AppConfig


class ChatConfig(AppConfig):  #Every Django app has a config class — Django uses this to set up the app
     # Sets the default type for auto-created primary keys (IDs)
    # BigAutoField = large integer IDs (can handle billions of records)
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'chat' # The name of this app — must match the folder name exactly
