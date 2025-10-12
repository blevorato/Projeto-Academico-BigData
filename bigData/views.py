from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import action
from rest_framework.response import Response
import random
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from .models import Empresa
from rest_framework import viewsets
from .serializers import EmpresaSerializer

# Create your views here.

def index(request):
    return render(request, 'bigData/index.html')

class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = Empresa.objects.all()
    serializer_class = EmpresaSerializer

    @action(detail=False, methods=['get'])
    def random(self, request):
        empresas = list(Empresa.objects.all())
        if not empresas:
            return Response({"detail": "Nenhuma empresa cadastrada."}, status=404)
        empresa = random.choice(empresas)
        serializer = self.get_serializer(empresa)
        return Response(serializer.data)