from django.urls import path
from . import views
from .views import learn_python

urlpatterns = [
    path('django_course/',views.learn_django,name="learn_django"),
    path('python_course/',views.learn_python,name='learn_python'),
]