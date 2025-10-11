from django.db import models

# Create your models here.

class Empresa(models.Model):
    nome = models.CharField(max_length=100)
    cnpj = models.CharField(max_length=20)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome}: {self.cnpj} at {self.timestamp}"