from django.template import loader
from django.http import HttpResponse

def course(request):
    template = loader.get_template('course/course.html')
    return HttpResponse(template.render())
