from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from jogos.models import Jogo
from jogos.forms import FormularioJogo
from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse


class TestesRegraNota(TestCase):
    '''Regra 1: não pode dar nota se o status for "Na Fila" ou "Jogando".
       Regra 2: a nota tem que estar entre 1 e 10.'''

    def setUp(self):
        self.usuario = User.objects.create_user(username='teste', password='123')

    def test_nota_invalida_quando_na_fila(self):
        jogo = Jogo(
            usuario=self.usuario,
            titulo='Elden Ring',
            plataforma='PS5',
            status='NA_FILA',
            nota=8,
        )
        with self.assertRaises(ValidationError):
            jogo.full_clean()

    def test_nota_invalida_quando_jogando(self):
        jogo = Jogo(
            usuario=self.usuario,
            titulo='Cyberpunk 2077',
            plataforma='PC',
            status='JOGANDO',
            nota=10,
        )
        with self.assertRaises(ValidationError):
            jogo.full_clean()

    def test_nota_valida_quando_zerado(self):
        jogo = Jogo(
            usuario=self.usuario,
            titulo='Hollow Knight',
            plataforma='Switch',
            status='ZERADO',
            nota=10,
        )
        # Não deve lançar exceção
        jogo.full_clean()

    def test_sem_nota_e_sempre_valido(self):
        jogo = Jogo(
            usuario=self.usuario,
            titulo='Space Marine 2',
            plataforma='Xbox',
            status='JOGANDO',
            nota=None,
        )
        jogo.full_clean()

    def test_nota_fora_do_intervalo_acima(self):
        jogo = Jogo(
            usuario=self.usuario,
            titulo='Elden Ring',
            plataforma='PS5',
            status='ZERADO',
            nota=11,
        )
        with self.assertRaises(ValidationError):
            jogo.full_clean()

    def test_nota_fora_do_intervalo_abaixo(self):
        jogo = Jogo(
            usuario=self.usuario,
            titulo='Elden Ring',
            plataforma='PS5',
            status='ZERADO',
            nota=0,
        )
        with self.assertRaises(ValidationError):
            jogo.full_clean()

    def test_nota_nos_limites_e_valida(self):
        jogo1 = Jogo(usuario=self.usuario, titulo='Jogo A', plataforma='PC', status='ZERADO', nota=1)
        jogo2 = Jogo(usuario=self.usuario, titulo='Jogo B', plataforma='PC', status='ZERADO', nota=10)
        jogo1.full_clean()
        jogo2.full_clean()


class TestesRegraTituloDuplicado(TestCase):
    '''Regra 3: não pode cadastrar o mesmo título para a mesma plataforma
       duas vezes (para o mesmo usuário).'''

    def setUp(self):
        self.usuario = User.objects.create_user(username='teste', password='123')
        Jogo.objects.create(
            usuario=self.usuario,
            titulo='The Witcher 3',
            plataforma='PC',
            status='ZERADO',
            nota=10,
        )

    def test_nao_permite_titulo_e_plataforma_repetidos(self):
        duplicado = Jogo(
            usuario=self.usuario,
            titulo='The Witcher 3',
            plataforma='PC',
            status='JOGANDO',
        )
        with self.assertRaises(ValidationError):
            duplicado.full_clean()

    def test_permite_mesmo_titulo_em_plataforma_diferente(self):
        outro = Jogo(
            usuario=self.usuario,
            titulo='The Witcher 3',
            plataforma='PS5',
            status='NA_FILA',
        )
        # Não deve lançar exceção
        outro.full_clean()

    def test_permite_mesmo_titulo_para_usuarios_diferentes(self):
        outro_usuario = User.objects.create_user(username='teste2', password='123')
        outro = Jogo(
            usuario=outro_usuario,
            titulo='The Witcher 3',
            plataforma='PC',
            status='NA_FILA',
        )
        # Não deve lançar exceção
        outro.full_clean()

class TestesFormularioJogo(TestCase):
    '''Garante que o ModelForm bloqueia título duplicado com mensagem
       amigável, sem deixar o erro virar um IntegrityError no banco.'''

    def setUp(self):
        self.usuario = User.objects.create_user(username='teste', password='123')
        Jogo.objects.create(
            usuario=self.usuario,
            titulo='The Witcher 3',
            plataforma='PC',
            status='ZERADO',
            nota=10,
        )

    def test_formulario_invalido_para_titulo_duplicado(self):
        form = FormularioJogo(data={
            'titulo': 'The Witcher 3',
            'plataforma': 'PC',
            'status': 'NA_FILA',
            'nota': '',
            'tempo_jogado': 0,
        }, usuario=self.usuario)

        self.assertFalse(form.is_valid())
        self.assertIn('titulo', form.errors)

    def test_formulario_valido_para_plataforma_diferente(self):
        form = FormularioJogo(data={
            'titulo': 'The Witcher 3',
            'plataforma': 'PS5',
            'status': 'NA_FILA',
            'nota': '',
            'tempo_jogado': 0,
        }, usuario=self.usuario)

        self.assertTrue(form.is_valid())

class TestesSegurancaAPI(APITestCase):
    '''Garante as regras de negócio da API: Token obrigatório e isolamento de dados.'''

    def setUp(self):
        self.usuario1 = User.objects.create_user(username='jogador1', password='123')
        self.usuario2 = User.objects.create_user(username='jogador2', password='123')

        # Criamos jogos para os dois usuários
        Jogo.objects.create(usuario=self.usuario1, titulo='The Last of Us', plataforma='PS5')
        Jogo.objects.create(usuario=self.usuario2, titulo='Halo', plataforma='Xbox')

        self.url_lista_jogos = '/api/jogos/'

    def test_erro_401_sem_token(self):
        '''A API deve retornar Erro 401 se não enviarmos o Token.'''
        response = self.client.get(self.url_lista_jogos)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_listar_apenas_jogos_do_usuario_logado(self):
        '''A API deve retornar apenas os jogos de quem é o dono do Token.'''
        # Simulamos o envio do Token do usuario1
        self.client.force_authenticate(user=self.usuario1)
        response = self.client.get(self.url_lista_jogos)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # O banco tem 2 jogos no total, mas a API deve retornar apenas o 1 jogo do usuario1
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['titulo'], 'The Last of Us')
