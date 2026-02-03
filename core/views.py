from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.views import View

class MainPageView(View):
    def get(self,request):
        products = Product.objects.all()
        
        context = {
            'products':products,
        }
         
        return render(request, 'index.html', context)
