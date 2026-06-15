from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.db.models import Q

from jogos.models import Jogo
from jogos.forms import FormularioJogo


class ListarJogos(LoginRequiredMixin, ListView):
    model = Jogo
    template_name = 'jogos/listar.html'
    context_object_name = 'jogos'

    def get_queryset(self):
        queryset = Jogo.objects.filter(usuario=self.request.user)

        busca = self.request.GET.get('busca', '').strip()
        if busca:
            queryset = queryset.filter(
                Q(titulo__icontains=busca) | Q(plataforma__icontains=busca)
            )

        status = self.request.GET.get('status', '').strip()
        if status:
            queryset = queryset.filter(status=status)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['status_choices'] = Jogo.STATUS_CHOICES
        return context


class CriarJogo(LoginRequiredMixin, CreateView):
    model = Jogo
    form_class = FormularioJogo
    template_name = 'jogos/novo.html'
    success_url = reverse_lazy('listar-jogos')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['usuario'] = self.request.user
        return kwargs


class EditarJogo(LoginRequiredMixin, UpdateView):
    model = Jogo
    form_class = FormularioJogo
    template_name = 'jogos/editar.html'
    success_url = reverse_lazy('listar-jogos')

    def get_queryset(self):
        return Jogo.objects.filter(usuario=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['usuario'] = self.request.user
        return kwargs


class ExcluirJogo(LoginRequiredMixin, DeleteView):
    model = Jogo
    template_name = 'jogos/deletar.html'
    success_url = reverse_lazy('listar-jogos')

    def get_queryset(self):
        return Jogo.objects.filter(usuario=self.request.user)
