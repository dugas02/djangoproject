from django.shortcuts import render
from django.http import HttpResponse


# Create an index view page.

def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")
