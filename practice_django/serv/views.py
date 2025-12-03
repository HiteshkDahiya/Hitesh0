from django.template import loader
from django.http import HttpResponse

def service1(request):
    template = loader.get_template('serv/service1.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))

def service2(request):
    template = loader.get_template('serv/service2.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))