from django.http import HttpResponse
from django.template import loader

def learn_django(request):
    template = loader.get_template("course/django.html")
    return HttpResponse(template.render())

def learn_python(request):
    template = loader.get_template("course/python.html")
    return HttpResponse(template.render())