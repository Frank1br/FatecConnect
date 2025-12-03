from django.contrib import admin
from .models import ContatoMonitor

@admin.register(ContatoMonitor)
class ContatoAdmin(admin.ModelAdmin):
    list_display = ('nomeMonitor', 'emailMonitor', 'disciplina', 'mensagem')
    search_fields = ('nomeMonitor', 'emailMonitor')
    readonly_fields = ('nomeMonitor', 'emailMonitor', 'disciplina', 'mensagem') 
