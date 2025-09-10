from django.db import models
from django.utils.timezone import now

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    # outros campos

    def __str__(self):
        return self.nome

class Editora(models.Model):
    nome = models.CharField(max_length=100)
    # outros campos

    def __str__(self):
        return self.nome

class Livro(models.Model):
    STATUS_CHOICES = [
        ('disponivel', 'Disponível'),
        ('emprestado', 'Emprestado'),
        ('reservado', 'Reservado'),
    ]

    fk_autor = models.ForeignKey(Autor, on_delete=models.CASCADE)
    fk_editora = models.ForeignKey(Editora, on_delete=models.CASCADE)
    titulo_livro = models.CharField(max_length=150)
    genero_livro = models.CharField(max_length=50, blank=True, null=True)
    ano_publicacao = models.PositiveSmallIntegerField(blank=True, null=True)
    numero_paginas = models.PositiveIntegerField(blank=True, null=True)
    capa = models.ImageField(upload_to='livro_capa/', blank=True, null=True)
    status_livro = models.CharField(max_length=10, choices=STATUS_CHOICES, default='disponivel')
    isbn = models.CharField(max_length=13, blank=True, null=True, unique=True)
    sinopse = models.TextField(blank=True, null=True)
    localizacao = models.CharField(max_length=100, blank=True, null=True)
    quantidade = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.titulo_livro