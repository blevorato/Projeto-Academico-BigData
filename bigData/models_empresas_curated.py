# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class EmpresasCurated(models.Model):
    cnpj = models.TextField(blank=True, null=True)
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
