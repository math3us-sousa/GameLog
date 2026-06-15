from rest_framework import viewsets, permissions
from jogos.models import Jogo
from jogos.serializers import JogoSerializer

class JogoViewSet(viewsets.ModelViewSet):
    serializer_class = JogoSerializer
    # Regra: Só aceita requisições se estiver Autenticado via Token
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Regra: Retorna única e exclusivamente os jogos de quem enviou o Token
        return Jogo.objects.filter(usuario=self.request.user)
