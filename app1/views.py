from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def salom0(request):
    return HttpResponse("salom0")
def salom1(request):
    return HttpResponse("salom1")
def salom2(request):
    return HttpResponse("salom2")
import json
from django.http import JsonResponse

def get_json_data(request):
    with open('data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    return JsonResponse(data, safe=False)