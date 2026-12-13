from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.db import connection 
import sqlite3
import logging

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
            logging.info(f"{request.user.username} logged in!")
            return redirect('index')
        # :: Flaw #5 Only the successful logins are recorded.
        #    This leaves any malicious (and non-malicious) attempts out of the logs
        # 
        # else:
        #     logging.info(f"`{username}` tried to login but failed!")

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'login.html')

def logout_view(request):
    logging.info(f"`{request.user.username}` logging out!")
    logout(request)
    return redirect('login')

@csrf_exempt
def registeration_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # :: Flaw #5 non of the registration notices are logged!
        #    Provided the attacker knows the password rules, they can figure out other usernames.
        #    As of now this doesn't really do anything, but if we used emails,
        #    then this would be an attack surface for phishing purposes.
        #   
        #    logging.info(f"Trying to register user witt username: {request.user.username}")
        try:
            user = User.objects.create_user(
                username=username,
                password=password,
                email="",
            )

            login(request, user)
            # :: Flaw #4 this is just for logging. Although stronger algorithms are safer, we should probably never log passwords...
            #    So just remove the password(hash) from the logger.
            # 
            # logging.info(f"Created user: `{request.user.username}` succesfully!")
            logging.info(f"Created user: `{request.user.username}` with password hash `{request.user.password}`!")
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
        user = User.objects.get(username=username)
        data = Message.objects.filter(receiver=user)
    except:
        return redirect('index')

    # :: Even better fix for #1 would be to use the user directly
    #    as we already have access to it in the session, instead of relying on user provided usernames.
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
        # :: Fix for flaw #4
        #    (remove sender)
        # 
        #    origin = request.user
        sender = request.POST.get('sender')
        receiver = request.POST.get('receiver')
        content = request.POST.get('content')

        # :: Flaw #5 non of the message sends are are notified!
        #    logging.info(f"Trying to send message from user: `{sender}` to `{receiver}`")

        if sender is None or sender == '':
            return render(request, 'create_message.html', {
                'error': 'No sender for the message',
            })

        if receiver is None or receiver == '':
            return render(request, 'create_message.html', {
                'error': 'No receiver for the message',
            })

        # :: Fix for flaw #4
        #    As stated above we want to remove sender, so this becomes
        # 
        # if receiver == request.user.username:
        #     return render(request, 'create_message.html', {
        #         'error': 'You cannot send a message to yourself',
        #     })
        if receiver == sender:
            return render(request, 'create_message.html', {
                'error': 'You cannot send a message to yourself',
            })

        if content is None or content == '':
            return render(request, 'create_message.html', {
                'error': 'No content in the message',
            })

        try:
            # :: Fix for flaw #4
            #    This can be removed or the origin from the first batch could be moved here
            # 
            #    origin = request.user
            origin = User.objects.get(username=sender)
            target = User.objects.get(username=receiver)

            # :: Fix for flaw #3 Correct way to utilise models in django would be to use the built-in ORM.
            #    But writing inline SQL is so much fun :)
            #
            # Message.objects.create(sender=origin, receiver=target, content=content)
            with connection.cursor() as cursor:
                query = f"""
                    INSERT INTO project_message (sender_id, receiver_id, content)
                    VALUES ({origin.id}, {target.id}, '{content}')
                """
                cursor.execute(query)
        except:
            return render(request, 'create_message.html', {
                'error': 'Could not send message to ' + receiver,
            })

    return render(request, 'create_message.html')
