from django.urls import path
from . import views as hv

urlpatterns = [
        path('hiteshdj/',hv.learn_django),
]