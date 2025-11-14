# from django.http import HttpResponse
from  django.shortcuts import render 

def homepage(request):
  # return HttpResponse("Hello World It's me, Django!")
  return render(request, 'home.html')

def about(request):
  # return HttpResponse("About page of myproject")
  return render(request, 'about.html')