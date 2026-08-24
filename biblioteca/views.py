from django.shortcuts import render
from .models import livro, funcionario
# Create your views here.

def inicial(request):
    return render(request, "registration/inicial.html")

def Livro(request):
    livros = livro.objects.all()
    return render(request, "registration/livro.html", {"livro":livros})
   
