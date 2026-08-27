from django.db import models

# Create your models here.

class livro(models.Model):
    titulo = models.CharField(max_length=50)
    descricao = models.TextField(null=True)
    autor = models.CharField(max_length=25)
    categoria = models.CharField(max_length=20)
    data_de_publicacao = models.DateField()
    disponivel = models.BooleanField(default=False)
    quantidade = models.IntegerField()

    def __str__(self):
        return self.titulo
    
class funcionario(models.Model):
    nome = models.CharField(max_length=25)
    salario = models.DecimalField(max_digits=7, decimal_places=2)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

