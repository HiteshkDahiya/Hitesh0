from django.urls import path
from . import views

urlpatterns = [
    path("skill/",views.skill,name='skill'),
    path("skill2/",views.skill2,name='skill2')
]