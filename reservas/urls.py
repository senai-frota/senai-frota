from django.urls import path
from .views import (
    ReservaListCreateView, ReservaDetailView,
    ReservaAprovacaoView, iniciar_reserva, finalizar_reserva
)

urlpatterns = [
    path('', ReservaListCreateView.as_view(), name='reserva-list-create'),
    path('<int:pk>/', ReservaDetailView.as_view(), name='reserva-detail'),
    path('<int:pk>/aprovar/', ReservaAprovacaoView.as_view(), name='reserva-aprovacao'),
    path('<int:pk>/iniciar/', iniciar_reserva, name='reserva-iniciar'),
    path('<int:pk>/finalizar/', finalizar_reserva, name='reserva-finalizar'),
]
