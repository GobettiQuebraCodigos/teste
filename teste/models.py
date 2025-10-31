from django.db import models

# Create your models here.
class Pessoa(models.Model):
    Nome = models.CharField(max_length=40)
    Idade = models.IntegerField()
    Peso = models.DecimalField(decimal_places=3, max_digits=10)

class Cachorro(models.Model):
    Raca = models.CharField(max_length=70)
    Tutor = models.CharField(max_length=70)
    Idade = models.IntegerField()
    Descricao = models.CharField()
    