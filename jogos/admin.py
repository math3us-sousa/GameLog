from django.contrib import admin
from jogos.models import Jogo


class JogoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'plataforma', 'status', 'nota', 'tempo_jogado', 'usuario')
    list_filter = ('status', 'plataforma')
    search_fields = ('titulo', 'plataforma')


admin.site.register(Jogo, JogoAdmin)
