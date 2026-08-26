from django.shortcuts import render
from .models import livro, funcionario
from django.contrib.auth.decorators import login_required
# Create your views here.

def inicial(request):
    return render(request, "registration/inicial.html")

def Livro(request, id):
    livros = livro.objects.get(id=id)
    return render(request, "registration/livro.html", {"livro":livros})

@login_required
def painel(request):
    return render(request, "registration/painel.html")
   
