from django.urls import path
from . import views


    # '' means the root URL 
    # When visited, Django calls login_view
    # name='login' lets us reference this URL by name anywhere in the project
urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),#calls register_view
    path('logout/', views.logout_view, name='logout'),#calls logout_view
    path('lobby/', views.lobby, name='lobby'),#calls lobby view
    path('room/<str:room_name>/', views.room, name='room'),
]