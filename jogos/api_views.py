from rest_framework import viewsets, permissions
from jogos.models import Jogo
from jogos.serializers import JogoSerializer
from rest_framework import generics
from django.contrib.auth.models import User
from jogos.serializers import RegistroSerializer

class JogoViewSet(viewsets.ModelViewSet):
    serializer_class = JogoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Jogo.objects.filter(usuario=self.request.user)


class RegistroAPIView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny] 
