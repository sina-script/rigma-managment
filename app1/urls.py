from django.urls import path
from .views import show_hello,show_users,show_automobiles


urlpatterns=[
    path('',show_hello),
    path('users',show_users),
    path('automobiles',show_automobiles),
]