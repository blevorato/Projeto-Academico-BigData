from rest_framework import serializers
from .models import EmpresasCurated

class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmpresasCurated
        fields = "__all__" 


