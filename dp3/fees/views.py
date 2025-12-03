from django.http import HttpResponse
from django.template import loader


def fees_python(request):
    template = loader.get_template('fees.html')
    return HttpResponse(template.render())






