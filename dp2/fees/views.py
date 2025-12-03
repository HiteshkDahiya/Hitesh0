from django.http import HttpResponse
from django.template import loader

def fees_python(request):
    template = loader.get_template('fees/python.html')
    return HttpResponse(template.render())

def fees_django(request):
    template = loader.get_template('fees/django.html')
    return HttpResponse(template.render())