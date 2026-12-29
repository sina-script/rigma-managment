from django.shortcuts import render
from django.http import HttpResponse
from .models import Customer

def show_hello(request):
    return HttpResponse("Hello dear user, welcome!")

def show_users(request):
    context=Customer.objects.all()
    return render(request,"users.html",{"users":context})

