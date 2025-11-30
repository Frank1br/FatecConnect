from django.db import models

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
