from django.urls import path
from . import views

urlpatterns = [
    path('',views.fees_python,name='fees_python'),
]