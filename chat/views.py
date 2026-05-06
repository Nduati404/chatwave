from django.shortcuts import render, redirect, get_object_or_404   # render = builds an HTML page to send back to the user
                                                                     # redirect = sends the user to a different URL 
                                                                   # get_object_or_404 = gets a database object, or shows a "404 Not Found" page
from django.contrib.auth import login, logout, authenticate  # login = logs a user in (creates a session)
                                                             # logout = logs a user out (destroys the session)
                                                             # authenticate = checks if username/password are correct
from django.contrib.auth.decorators import login_required  # login_required = a decorator that blocks non-logged-in users from accessing a view
from django.contrib.auth.models import User
from .models import Room, Message

def login_view(request):  #handles the login page
    if request.method == 'POST': # Check if the user submitted the form (POST) or just visiting the page (GET)
        username = request.POST['username']  # Get the chosen username from the form
        password = request.POST['password']
        user = authenticate(request, username=username, password=password) # Check if a user with this username already exists in the database
        if user:
            login(request, user)
            return redirect('lobby')
        else:
            return render(request, 'chat/login.html', {'error': 'Invalid credentials'})
    return render(request, 'chat/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():   # If yes, show an error — can't have two users with the same name
            return render(request, 'chat/register.html', {'error': 'Username already taken'})
        user = User.objects.create_user(username=username, password=password) # Create the new user in the database (password is automatically hashed/encrypted)
        login(request, user)
        return redirect('lobby')
    return render(request, 'chat/register.html')

def logout_view(request):
    logout(request)
    return redirect('login')
#@login_required means only logged-in users can access this view
# If not logged in, Django redirects them to the 'login' page
@login_required(login_url='login')
def lobby(request):
    rooms = Room.objects.all()
    return render(request, 'chat/lobby.html', {'rooms': rooms})

@login_required(login_url='login')
def room(request, room_name):
    room = get_object_or_404(Room, name=room_name)
    messages = Message.objects.filter(room=room).order_by('timestamp')[:50]
    return render(request, 'chat/room.html', {
        'room': room,
        'messages': messages,
    })