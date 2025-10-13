from django.db import models
import re

class EmpresasCurated(models.Model):
    cnpj = models.CharField(primary_key=True, max_length=32, db_column='cnpj')
    situacao_cadastral = models.TextField(blank=True, null=True)
    data_situacao_cadastral = models.DateField(blank=True, null=True)
    data_inicio_atividade = models.DateField(blank=True, null=True)
    natureza_juridica = models.TextField(blank=True, null=True)
    uf = models.TextField(blank=True, null=True)
    municipio = models.TextField(blank=True, null=True)
    capital_social = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    porte_empresa = models.TextField(blank=True, null=True)
    insert_dtm = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'empresas_curated'
        ordering = ["cnpj"] 

