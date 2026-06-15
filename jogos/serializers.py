from rest_framework import serializers
from jogos.models import Jogo

class JogoSerializer(serializers.ModelSerializer):
    # Ocultamos o usuário do JSON e injetamos automaticamente o usuário logado no momento
    usuario = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Jogo
        fields = ['id', 'usuario', 'titulo', 'plataforma', 'status', 'nota', 'tempo_jogado', 'imagem']

    def validate(self, attrs):
        # Reforçando a validação da Regra 1 na API
        status_jogo = attrs.get('status')
        nota = attrs.get('nota')

        if nota is not None and status_jogo in Jogo.STATUS_SEM_NOTA:
            raise serializers.ValidationError({
                'nota': 'Não é possível dar nota para um jogo "Na Fila" ou "Jogando".'
            })
        return attrs
