from django.template import loader
from django.http import HttpResponse
from .models import Members
import datetime

def members(request):
    mymembers = Members.objects.all().values()
    template = loader.get_template('all_members.html')
    context = {
        'mymembers' : mymembers,
    }
    
    return HttpResponse(template.render(context,request))

def details(request,slug):
    mymember = Members.objects.get(slug=slug)
    template = loader.get_template('details.html')
    context = {
        'mymember' : mymember,
    }

    return HttpResponse(template.render(context,request))

def main(request):
    template = loader.get_template('main.html')
    return HttpResponse(template.render())

def testing(request):
    mydata = Members.objects.all()
    template = loader.get_template('testing.html')
    context = {
        'mymembers' : mydata,
        'heading': 'Hello &lt;i>my&lt;/i> World!',
        'fruits': ['','mango','banana','apple'],
        'cars':
        [
            {
                'brand':'Ford',
                'model':'model1',
                'year':'year1',
            },
            {
                'brand':'Ford',
                'model':'model2',
                'year':'year2',
            },
            {
                'brand':'Ford',
                'model':'model3',
                'year':'year3',
            },
            {
                'brand':'Volvo',
                'model':'model1',
                'year':'year1',
            },
            {
                'brand':'Volvo',
                'model':'model2',
                'year':'year2',
            }
        ],
        'x':5,
        'y':'flowers are \n beautifull and \n \n they are smell of environment.',
        'mydate':datetime.datetime.now(),
        'date':datetime.datetime(2050,12,12),
    }
    return HttpResponse(template.render(context,request))
    
def bugtemplate(request):
    template = loader.get_template("404.html")
    return HttpResponse(template.render(request))
