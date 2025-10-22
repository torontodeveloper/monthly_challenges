from django.http import HttpResponse
from icecream import ic

def home(request,month):
    ic(month)
    return HttpResponse('Welcome to Challenges****')   
