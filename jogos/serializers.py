from rest_framework import serializers
from jogos.models import Jogo
from django.contrib.auth.models import User

class JogoSerializer(serializers.ModelSerializer):
    usuario = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Jogo
        fields = ['id', 'usuario', 'titulo', 'plataforma', 'status', 'nota', 'tempo_jogado', 'imagem']

    def validate(self, attrs):
        status_jogo = attrs.get('status')
        nota = attrs.get('nota')

        if nota is not None and status_jogo in Jogo.STATUS_SEM_NOTA:
            raise serializers.ValidationError({
                'nota': 'Não é possível dar nota para um jogo "Na Fila" ou "Jogando".'
            })
        return attrs


class RegistroSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'password']
        # Faz com que a senha não seja lida, apenas escrita
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        # Usa o create_user para criptografar a senha corretamente no banco
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user
