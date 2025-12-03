from django.http import HttpResponse
from django.template import loader


def home(request):
    template = loader.get_template('core/home.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))

def home2(request):
    template = loader.get_template('core/home2.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))

def hello(request):
    template = loader.get_template('core/hello.html')
    context = {
        'HELLO': 'hello'
    }
    return HttpResponse(template.render(context, request))

import os
import django
# Set the Django settings module (replace 'your_project.settings' with your actual settings module)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'practice_django.settings')

# Initialize Django
django.setup()

# Now you can access settings
from django.conf import settings
#
# file_path = os.path.join(settings.BASE_DIR, 'core', 'base.html')
#
# print("File path:", file_path)

# file_path2 = r"C:\Users\Admin\Desktop\Hitesh\practice_django\core\templates\core\base.html"
# file_path3 = r"/core/templates/ex/base2.html"
#
#
# with open(file_path2, "r", encoding="utf-8") as file:
#     content = file.read()
#
# with open(file_path3, "r", encoding="utf-8") as file:
#     content2 = file.read()
#
# if content == content2:
#     print("Yes")
# else:
#     print("No")






