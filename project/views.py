from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
import sqlite3

from .models import User
from .models import Message

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('index')

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@csrf_exempt
def registeration_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = User.objects.create_user(
                username=username,
                password=password,
                email="",
            )

            login(request, user)
            return redirect('index')
        except:
            return render(request, 'registeration.html', {
                'error': 'could not create the account'
            })

    return render(request, 'registeration.html')

        

@login_required
def index_view(request):
    return render(request, 'index.html')

@login_required
def messages_view(request, username):
    # :: Quick fix for flaw #1
    # 
    # if username != request.user.username:
    #     return redirect('index')

    try:
        print(username)
        user = User.objects.get(username=username)
        data = Message.objects.filter(receiver=user)
        print(data)
    except:
        return redirect('index')

    # :: Even better would be to use the user directly as we already have access to it in the session,
    #    instead of relying on user submitted usernames.
    #    This way we would also only expose the url instead of the username in the history!
    # 
    # try:
    #     data = Message.objects.filter(receiver=request.user)
    # except:
    #     return redirect('index')

      

    return render(request, 'messages.html', { "messages": data })

@csrf_exempt
@login_required
def create_message_view(request):
    if request.method == 'POST':
        receiver = request.POST.get('receiver')
        content = request.POST.get('content')

        if receiver is None or receiver == '':
            return render(request, 'create_message.html', {
                'error': 'No receiver for the message',
            })

        if receiver == request.user.username:
            return render(request, 'create_message.html', {
                'error': 'You cannot send a message to yourself',
            })

        if content is None or content == '':
            return render(request, 'create_message.html', {
                'error': 'No content in the message',
            })

        try:
            target = User.objects.get(username=receiver)
            Message.objects.create(sender=request.user, receiver=target, content=content)
        except:
            return render(request, 'create_message.html', {
                'error': 'Could not send message to ' + receiver,
            })

    return render(request, 'create_message.html')
