from django.views.generic import View, TemplateView
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Sum

from gamelog.forms import FormularioRegistro
from jogos.models import Jogo


class Login(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        return render(request, 'autenticacao.html', {})

    def post(self, request):
        nome_usuario = request.POST.get('username')
        senha = request.POST.get('password')

        usuario = authenticate(request, username=nome_usuario, password=senha)

        if usuario is not None and usuario.is_active:
            login(request, usuario)
            return redirect('home')

        return render(request, 'autenticacao.html', {'erro': 'Usuário ou senha inválidos.'})


class Home(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        jogos_usuario = Jogo.objects.filter(usuario=self.request.user)

        context['total_jogos'] = jogos_usuario.count()
        context['total_horas'] = jogos_usuario.aggregate(soma=Sum('tempo_jogado'))['soma'] or 0
        context['total_zerados'] = jogos_usuario.filter(status='ZERADO').count()
        context['total_fila'] = jogos_usuario.filter(status='NA_FILA').count()
        context['jogando'] = jogos_usuario.filter(status='JOGANDO')[:4]

        return context


class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('index')


class Registro(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('home')
        form = FormularioRegistro()
        return render(request, 'registro.html', {'form': form})

    def post(self, request):
        form = FormularioRegistro(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('home')
        return render(request, 'registro.html', {'form': form})
