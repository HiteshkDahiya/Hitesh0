from django.template import loader
from django.http import HttpResponse

def home(request):
    template = loader.get_template('core/home.html')
    return HttpResponse(template.render())

def about(request):
    template = loader.get_template('core/about.html')
    return HttpResponse(template.render())