from django.http import HttpResponse
from django.template import loader

# Create your views here.
def django_fees(request):
    template = loader.get_template("fees_templates/django_fees.html")
    return HttpResponse(template.render())

def python_fees(request):
    template = loader.get_template("fees_templates/python_fees.html")
    return HttpResponse(template.render())
