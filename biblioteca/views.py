from django.db.models import Count, Q, Sum
from .models import livro, funcionario
from django.shortcuts import get_object_or_404, render
from django.contrib.admin.views.decorators import staff_member_required


def _resumo_acervo():
    todos_livros = livro.objects.all()
    total_livros = todos_livros.count()
    total_disponiveis = todos_livros.filter(disponivel=True, quantidade__gt=0).count()
    total_exemplares = todos_livros.aggregate(total=Sum("quantidade"))["total"] or 0

    return {
        "total_livros": total_livros,
        "total_disponiveis": total_disponiveis,
        "total_indisponiveis": total_livros - total_disponiveis,
        "total_exemplares": total_exemplares,
    }


def inicial(request):
    busca = request.GET.get("q", "").strip()
    categoria_atual = request.GET.get("categoria", "").strip()
    livros = livro.objects.all().order_by("titulo")

    if busca:
        livros = livros.filter(
            Q(titulo__icontains=busca)
            | Q(autor__icontains=busca)
            | Q(categoria__icontains=busca)
        )

    if categoria_atual:
        livros = livros.filter(categoria=categoria_atual)

    categorias = (
        livro.objects.exclude(categoria="")
        .values_list("categoria", flat=True)
        .distinct()
        .order_by("categoria")
    )

    contexto = {
        **_resumo_acervo(),
        "livros": livros,
        "categorias": categorias,
        "busca": busca,
        "categoria_atual": categoria_atual,
        "total_resultados": livros.count(),
    }

    return render(request, "registration/inicial.html", contexto)


def detalhe_livro(request, id):
    livro_atual = get_object_or_404(livro, id=id)
    livros_relacionados = (
        livro.objects.filter(categoria=livro_atual.categoria)
        .exclude(id=livro_atual.id)
        .order_by("titulo")[:3]
    )

    return render(
        request,
        "registration/livro.html",
        {"livro": livro_atual, "livros_relacionados": livros_relacionados},
    )

@staff_member_required(login_url="/login/")
def painel(request):
    contexto = {
        **_resumo_acervo(),
        "funcionarios_ativos": funcionario.objects.filter(ativo=True).count(),
        "categorias": livro.objects.values("categoria")
        .annotate(total=Count("id"))
        .order_by("categoria"),
        "livros_recentes": livro.objects.order_by("-data_de_publicacao", "titulo")[:5],
    }

    return render(request, "registration/painel.html", contexto)
   
