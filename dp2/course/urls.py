from django.urls import path
from . import views

urlpatterns = [
    path('django/',views.learn_django,name='learn_django'),
    path('python/',views.learn_python,name='learn_python'),
]