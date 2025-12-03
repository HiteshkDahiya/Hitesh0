from django.urls import path
from . import views

urlpatterns = [
    path('contact/',views.contact,name='contact'),
    path('contact2/',views.contact2,name='contact2'),

]
