from django.shortcuts import render
from django.http import HttpResponse
from .models import Customer,Product

def show_hello(request):
    return HttpResponse("Hello dear user, welcome!")

def show_users(request):
    context=Customer.objects.all()
    return render(request,"users.html",{"users":context})

def show_automobiles(request):
    context=Product.objects.all()
    return render(request,"automobiles.html",{"automobiles":context})