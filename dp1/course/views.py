from django.shortcuts import render

def learn_django(request):
    context = {
        'st': 'django is awesome'
    }
    return render(request,'course/dj.html',context)

def learn_python(request):
    context = {
        'st': 'python is awesome'
    }
    return render(request,'course/py.html',context)







