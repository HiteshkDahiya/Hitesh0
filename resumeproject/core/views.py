from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render

def home(request):
    template = loader.get_template('core/home.html')
    return HttpResponse(template.render())

def contact(request):
    template = loader.get_template('core/contact.html')
    return HttpResponse(template.render())