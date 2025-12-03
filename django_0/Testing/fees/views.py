from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

# Create your views here.
def learn_django(request):
    return HttpResponse("Hello World")

def learn_arith(request):
    a = 10 + 10
    return HttpResponse(a)
def learn_html(request):
    a = '<h1>h1 tag in django</h1>'
    return HttpResponse(a)
def learn_formate(request):
    a = 'Hitesh'
    return HttpResponse(f"my name is {a}")