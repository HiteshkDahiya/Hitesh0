from django.http import HttpResponse
from django.template import loader

# Create your views here.
def learn_django(request):
    template = loader.get_template("course_templates/django_course.html")
    return HttpResponse(template.render())

def learn_python(request):
    template = loader.get_template("course_templates/python_course.html")
    return HttpResponse(template.render())