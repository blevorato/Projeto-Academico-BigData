from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('bigData/', include('bigData.urls')), 
    path('api/', include('bigData.urls')),      # << necessário pra /api/empresas/random/
]
