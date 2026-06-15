from django.urls import path
from jogos.views import ListarJogos, CriarJogo, EditarJogo, ExcluirJogo

urlpatterns = [
    path('', ListarJogos.as_view(), name='listar-jogos'),
    path('novo/', CriarJogo.as_view(), name='criar-jogo'),
    path('editar/<int:pk>/', EditarJogo.as_view(), name='editar-jogo'),
    path('excluir/<int:pk>/', ExcluirJogo.as_view(), name='excluir-jogo'),
]
