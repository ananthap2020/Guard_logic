from django.shortcuts import render
from django.http import HttpResponse


def index(request):
    return render(request,"home.html")

def about_us(request):
    return render(request,"about_us.html")
