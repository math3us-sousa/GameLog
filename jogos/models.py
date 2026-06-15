from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator


class Jogo(models.Model):

    STATUS_CHOICES = (
        ('NA_FILA', 'Na Fila'),
        ('JOGANDO', 'Jogando'),
        ('PAUSADO', 'Pausado'),
        ('ZERADO', 'Zerado'),
        ('ABANDONADO', 'Abandonado'),
    )

    STATUS_SEM_NOTA = ('NA_FILA', 'JOGANDO')

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='jogos')
    titulo = models.CharField(max_length=150)
    plataforma = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NA_FILA')

    nota = models.IntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text='Nota de 1 a 10 (deixe em branco se ainda não tiver terminado).'
    )

    tempo_jogado = models.FloatField(default=0)
    imagem = models.ImageField(upload_to='jogos/capas/', null=True, blank=True)

    class Meta:
        unique_together = ('usuario', 'titulo', 'plataforma')
        ordering = ['-id']

    def __str__(self):
        return f'{self.titulo} ({self.plataforma})'

    def clean(self):
        super().clean()
        if self.nota is not None and self.status in self.STATUS_SEM_NOTA:
            raise ValidationError({
                'nota': 'Não é possível dar uma nota para um jogo "Na Fila" ou "Jogando".'
            })
