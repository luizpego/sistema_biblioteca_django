from django.contrib import admin
from .models import funcionario, livro

admin.site.site_header = "Biblioteca Aurora"
admin.site.site_title = "Biblioteca Aurora"
admin.site.index_title = "Administracao do acervo"


@admin.register(livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "categoria", "quantidade", "disponivel")
    list_filter = ("categoria", "disponivel", "data_de_publicacao")
    search_fields = ("titulo", "autor", "categoria")
    ordering = ("titulo",)


@admin.register(funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ("nome", "salario", "ativo")
    list_filter = ("ativo",)
    search_fields = ("nome",)
    ordering = ("nome",)
