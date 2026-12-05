"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, re_path

from .views import index_view as index, login_view as login, logout_view as logout, registeration_view as registeration
from .views import messages_view as messages, create_message_view as create_message

urlpatterns = [
    path('', index, name='index'),
    path('login', login, name='login'),
    path('logout', logout, name='logout'),
    path('registration', registeration, name='registration'),

    path("messages/<str:username>/", messages, name="messages"),
    path("create_message", create_message, name="create_message"),

    re_path(r'^.*$', index),
]
