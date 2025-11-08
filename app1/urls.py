from django.urls import path
from app1.views import *

urlpatterns = [
    path('salom0/',salom0),
    path('salom1/', salom1),
    path('salom2/',salom2),
    path('jsonfile/',get_json_data),
]