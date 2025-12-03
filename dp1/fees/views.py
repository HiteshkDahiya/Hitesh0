from django.shortcuts import render

def learn_django(request):
    return render(request,'fees/dj.html')
def learn_python(request):
    return render(request,'fees/py.html')