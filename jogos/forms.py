from django.forms import ModelForm, TextInput, NumberInput, Select, ClearableFileInput
from jogos.models import Jogo


class FormularioJogo(ModelForm):
    '''Formulário para criar/editar um jogo. O campo usuario é preenchido
    automaticamente com o usuário logado, recebido via __init__.'''

    class Meta:
        model = Jogo
        exclude = ['usuario']
        widgets = {
            'titulo': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Elden Ring',
            }),
            'plataforma': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: PC, PS5, Switch...',
                'list': 'plataformas-sugeridas',
            }),
            'status': Select(attrs={'class': 'form-select'}),
            'nota': NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 10,
                'placeholder': 'De 1 a 10',
            }),
            'tempo_jogado': NumberInput(attrs={
                'class': 'form-control',
                'min': 0,
                'step': '0.5',
                'placeholder': '0',
            }),
            'imagem': ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/png, image/jpeg',
            }),
        }

    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)
        if usuario is not None:
            self.instance.usuario = usuario

    def clean(self):
        '''Regra 3 aplicada aqui no form, com mensagem amigável — evita o
        IntegrityError, já que `usuario` está excluído dos campos do form
        e por isso o ModelForm não checa o unique_together sozinho.'''
        cleaned_data = super().clean()
        titulo = cleaned_data.get('titulo')
        plataforma = cleaned_data.get('plataforma')

        if titulo and plataforma and self.instance.usuario_id:
            duplicado = Jogo.objects.filter(
                usuario_id=self.instance.usuario_id,
                titulo__iexact=titulo,
                plataforma__iexact=plataforma,
            )
            if self.instance.pk:
                duplicado = duplicado.exclude(pk=self.instance.pk)

            if duplicado.exists():
                self.add_error('titulo', 'Você já tem um jogo com esse título cadastrado nessa plataforma.')

        return cleaned_data
