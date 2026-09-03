from django.shortcuts import render
from django.http import HttpResponse

def say_hi(response):
    return HttpResponse('Hello welcome to Linways')

