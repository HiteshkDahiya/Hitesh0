
from django.urls import path
from . import views as fv

urlpatterns = [
    path('learndj/',fv.learn_django),
    path('learnat/',fv.learn_arith),
    path('learnht/',fv.learn_html),
    path('learnfo/',fv.learn_formate),
]