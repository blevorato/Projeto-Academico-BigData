from django.urls import path
from . import views

from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmpresaViewSet

router = DefaultRouter()
router.register(r'empresas', EmpresaViewSet, basename='empresa')

urlpatterns = [
    path('', views.index, name='index'),
    path('api/', include(router.urls)),
]