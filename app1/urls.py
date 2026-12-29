from django.urls import path
from .views import show_hello,show_users


urlpatterns=[
    path('',show_hello),
    path('users',show_users),
]