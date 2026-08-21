from django.shortcuts import render
from .models import livro, funcionario
# Create your views here.

def inicial(request):
    return render(request, "registration/inicial.html")

def livro(request):
    return render(request, "registration/livro.html")