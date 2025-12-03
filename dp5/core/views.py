from django.template import loader
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    template = loader.get_template('core/home.html')
    return HttpResponse(template.render({'d':'C#'}))

def about(request):
    # template = loader.get_template('core/about.html')
    # return HttpResponse(template.render())
    return render(request,'core/home.html')