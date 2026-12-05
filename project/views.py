from django.http import HttpResponseRedirect
from django.contrib import messages as notification
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import PermissionDenied
import sqlite3

from django.shortcuts import render

def login(request):
    return render(request, 'login.html')

@login_required
def index(request):
    return render(request, 'index.html')
