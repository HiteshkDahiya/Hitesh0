from django.http import HttpResponse
from django.template import loader

def skills(request):
    template = loader.get_template('edu/skill.html')
    return HttpResponse(template.render())
