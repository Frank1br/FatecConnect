from djongo import models
from django.contrib.auth.models import AbstractUser

##### MODELO DE USUÁRIO CUSTOMIZADO (Cobre Aluno, Monitor e Coordenador)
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

    _id = models.ObjectIdField()
    tipo = models.CharField(max_length=20, choices=TIPOS_USUARIO, default='ALUNO')

    # Campos específicos para o Monitor
    materia = models.CharField(max_length=100, blank=True, null=True)
    status_aprovacao = models.CharField(max_length=20, choices=STATUS_MONITOR, default='PENDENTE', blank=True)

    class Meta:
        db_table = 'usuarios'

    def __str__(self):
        return f"{self.username} ({self.get_tipo_display()})"


#### MODELO DE SOLICITAÇÃO DE MONITORIA
class Solicitacao(models.Model):
    STATUS_SOLICITACAO = (
        ('PENDENTE', 'Pendente'),
        ('ACEITO', 'Aceito'),
        ('RECUSADO', 'Recusado'),
        ('CONCLUIDO', 'Concluído'),
    )

    _id = models.ObjectIdField()

    # Dados do Aluno (embedding para performance)
    aluno_id = models.CharField(max_length=100)
    aluno_nome = models.CharField(max_length=150)

    # Dados do Monitor (embedding para performance)
    monitor_id = models.CharField(max_length=100)
    monitor_nome = models.CharField(max_length=150)
    materia_solicitada = models.CharField(max_length=100)

    # Dados do Pedido
    duvida = models.TextField()
    dia = models.CharField(max_length=50, help_text="Ex: Segunda, 20/11")
    horario = models.CharField(max_length=50, help_text="Ex: 18:00")

    # Resposta do Monitor
    link_meeting = models.URLField(blank=True, null=True)
    observacoes = models.TextField(blank=True, null=True, help_text="Observações do monitor sobre a solicitação")
    status = models.CharField(max_length=20, choices=STATUS_SOLICITACAO, default='PENDENTE')

    data_criacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'solicitacoes'

    def __str__(self):
        return f"{self.materia_solicitada} - {self.dia} às {self.horario}"


#### MODELO DE MONITORIA (Horários disponíveis dos monitores)
class Monitoria(models.Model):
    _id = models.ObjectIdField()
    monitor = models.ForeignKey(Usuario, on_delete=models.CASCADE, limit_choices_to={'tipo': 'MONITOR'})
    nome_disciplina = models.CharField(max_length=100)
    horario = models.CharField(max_length=50)
    link = models.URLField(blank=True, null=True)
    imagem = models.ImageField(upload_to='monitorias/', blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'monitorias'

    def __str__(self):
        return f"{self.nome_disciplina} - {self.monitor.username}"


#### MODELO DE CONTATO DO MONITOR (Mensagens enviadas por alunos)
class ContatoMonitor(models.Model):
    _id = models.ObjectIdField()
    nomeMonitor = models.CharField(max_length=100)
    emailMonitor = models.EmailField()
    disciplina = models.TextField()
    mensagem = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'contatos_monitor'

    def __str__(self):
        return f"Mensagem de {self.nomeMonitor}"
