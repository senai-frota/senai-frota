from django.urls import path
from .views import (
    VistoriaListCreateView, VistoriaDetailView,
    FotoVistoriaListCreateView, FotoVistoriaDetailView,
    upload_multiplas_fotos
)

urlpatterns = [
    path('', VistoriaListCreateView.as_view(), name='vistoria-list-create'),
    path('<int:pk>/', VistoriaDetailView.as_view(), name='vistoria-detail'),
    path('<int:vistoria_id>/upload-fotos/', upload_multiplas_fotos, name='vistoria-upload-fotos'),
    path('fotos/', FotoVistoriaListCreateView.as_view(), name='foto-list-create'),
    path('fotos/<int:pk>/', FotoVistoriaDetailView.as_view(), name='foto-detail'),
]
