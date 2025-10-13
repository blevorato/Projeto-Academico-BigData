import re, random
from django.db.models.functions import Random
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import EmpresasCurated
from .serializers import EmpresaSerializer

class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = EmpresasCurated.objects.all()
    serializer_class = EmpresaSerializer
    

    @action(detail=False, methods=['get'])
    def random(self, request):
        # forma performática no Postgres
        empresa = EmpresasCurated.objects.order_by(Random()).first()
        if not empresa:
            return Response({"detail": "Nenhuma empresa cadastrada."}, status=404)
        return Response(self.get_serializer(empresa).data)

    @action(detail=False, methods=['get'], url_path='by_cnpj')
    def by_cnpj(self, request):
        raw = request.query_params.get('cnpj', '')
        cnpj = re.sub(r'\D', '', raw)
        if len(cnpj) != 14:
            return Response({"detail": "CNPJ inválido. Envie 14 dígitos."}, status=400)
        empresa = EmpresasCurated.objects.filter(cnpj__regex=fr'^"?{cnpj}"?$').first()
        if not empresa:
            return Response({"detail": "CNPJ não encontrado."}, status=404)
        return Response(self.get_serializer(empresa).data)

    @action(detail=False, methods=['get'], url_path='random_cnpj')
    def random_cnpj(self, request):
        cnpj = (EmpresasCurated.objects.order_by(Random())
                .values_list('cnpj', flat=True).first())
        if not cnpj:
            return Response({"detail": "Nenhuma empresa cadastrada."}, status=404)
        return Response({"cnpj": re.sub(r'\D', '', str(cnpj))})
