# filme/models.py

from django.db import models

class Filme(models.Model):
    titulo = models.CharField(max_length=255)
    diretor = models.CharField(max_length=255)
    ano_lancamento = models.IntegerField()
    resumo = models.TextField()

    def __str__(self):
        return self.titulo
