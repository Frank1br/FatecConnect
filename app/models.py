from django.db import models
from django.contrib.auth.models import User

class Solicitacao(models.Model):
    titulo = models.CharField(max_length=100)
    status = models.CharField(
        max_length=20,
        choices=[
            ('pendente', 'Pendente'),
            ('aceito', 'Aceito'),
            ('recusado', 'Recusado')
        ],
        default='pendente'
    )

    def __str__(self):
        return self.titulo

class Monitoria(models.Model):
    monitor = models.ForeignKey(User, on_delete=models.CASCADE)  
    nome_disciplina = models.CharField(max_length=100)
    horario = models.CharField(max_length=50)
    link = models.URLField(blank=True, null=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome_disciplina} - {self.monitor.username}"

class Monitor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    matter_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - {self.matter_name}"
    
class ContatoMonitor(models.Model):
    nomeMonitor = models.CharField(max_length=100)
    emailMonitor = models.EmailField()
    disciplina = models.TextField()
    mensagem = models.TextField()

    def __str__(self):
        return f"Mensagem de {self.nomeMonitor}"
