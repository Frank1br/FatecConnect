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

class Monitor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    matter_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} - {self.matter_name}"