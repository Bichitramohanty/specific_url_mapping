from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def captain (request):
    return HttpResponse("virat kholi is the captain of rcb")