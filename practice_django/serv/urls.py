from django.urls import path
from . import views

urlpatterns = [
    path('services/',views.service1,name='service1'),
    path('services2/',views.service2,name='service2')
]