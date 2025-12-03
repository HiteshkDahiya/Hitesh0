from django.http import HttpResponse
from django.template import loader

def contact(request):
    template = loader.get_template('cont/contact.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context,request))

def contact2(request):
    template = loader.get_template('cont/contact2.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context,request))
