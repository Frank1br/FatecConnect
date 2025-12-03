from django.db import models
<<<<<<< HEAD
from django.contrib.auth.models import AbstractUser

##### MODELO DE USUÁRIO (Cobre Aluno, Monitor e Coordenador)
class Usuario(AbstractUser):
    TIPOS_USUARIO = (
        ('ALUNO', 'Aluno'),
        ('MONITOR', 'Monitor'),
        ('COORDENADOR', 'Coordenador'),
    )
    
    STATUS_MONITOR = (
        ('PENDENTE', 'Pendente'),
        ('APROVADO', 'Aprovado'),
        ('RECUSADO', 'Recusado'),
    )

    tipo = models.CharField(max_length=20, choices=TIPOS_USUARIO, default='ALUNO')
    
    # Campos específicos para o Monitor
    materia = models.CharField(max_length=100, blank=True, null=True)
    status_aprovacao = models.CharField(max_length=20, choices=STATUS_MONITOR, default='PENDENTE', blank=True)

    def __str__(self):
        return f"{self.username} ({self.get_tipo_display()})"


#### MODELO DE SOLICITAÇÃO (Atualizado para o Dashboard)
class Solicitacao(models.Model):
    STATUS_SOLICITACAO = (
        ('PENDENTE', 'Pendente'),
        ('ACEITO', 'Aceito'),
        ('RECUSADO', 'Recusado'),
        ('CONCLUIDO', 'Concluído'), # Adicionei Concluído pois será útil para os KPIs
    )

    # --- EMBEDDING (Dados fixos para performance de leitura) ---
    aluno_id = models.CharField(max_length=100) 
    aluno_nome = models.CharField(max_length=150)
    
    monitor_id = models.CharField(max_length=100)
    monitor_nome = models.CharField(max_length=150)
    materia_solicitada = models.CharField(max_length=100)
    # -------------------------------------------------------------

    #### Dados do Pedido (Separados conforme o Design)
    duvida = models.TextField()
    
    # MUDANÇA AQUI: Quebramos em Dia e Horário separados
    dia = models.CharField(max_length=50, help_text="Ex: Segunda, 20/11") 
    horario = models.CharField(max_length=50, help_text="Ex: 18:00")
    
    #### Resposta do Monitor
    link_meeting = models.URLField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_SOLICITACAO, default='PENDENTE')
    
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.materia_solicitada} - {self.dia} às {self.horario}"
=======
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
>>>>>>> develop
