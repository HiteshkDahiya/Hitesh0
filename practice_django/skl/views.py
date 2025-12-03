from django.template import loader
from django.http import HttpResponse

def skill(request):
    template=loader.get_template('skl/skill.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))

def skill2(request):
    template=loader.get_template('skl/skill2.html')
    context ={
            'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))