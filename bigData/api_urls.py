# bigData/api_urls.py
from rest_framework.routers import DefaultRouter
from .views import EmpresaViewSet

router = DefaultRouter()
router.register(r'empresas', EmpresaViewSet, basename='empresas')

# ISSO precisa ser uma LISTA (ou Sequência) de padrões.
urlpatterns = router.urls
