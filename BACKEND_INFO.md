# 🔧 FatecConnect - Documentação do Backend

## 📌 Tecnologias Utilizadas

- **Framework**: Django 3.1.12
- **ORM**: Djongo 1.3.7 (Django + MongoDB)
- **Banco de Dados**: MongoDB (NoSQL)
- **Python**: 3.10 (requerido)
- **Autenticação**: Django Auth com model customizado

---

## 🗄️ Estrutura do Banco de Dados

### Collection: `usuarios`

Model Django: `Usuario` (herda de `AbstractUser`)

```python
{
    "_id": ObjectId,
    "username": String,
    "email": String,
    "first_name": String,
    "last_name": String,
    "tipo": String,  # ALUNO | MONITOR | COORDENADOR
    "materia": String,  # Apenas para MONITOR
    "status_aprovacao": String,  # PENDENTE | APROVADO | RECUSADO (MONITOR)
    "password": String (hashed),
    "date_joined": DateTime,
    "last_login": DateTime,
    "is_active": Boolean,
    "is_staff": Boolean,
    "is_superuser": Boolean
}
```

**Índices recomendados:**
- `username` (unique)
- `email` (unique)
- `tipo`

---

### Collection: `monitorias`

Model Django: `Monitoria`

```python
{
    "_id": ObjectId,
    "monitor": ObjectId,  # FK para Usuario
    "nome_disciplina": String,
    "horario": String,
    "link": String (URL),
    "imagem": String (file path),  # upload_to='monitorias/'
    "criado_em": DateTime
}
```

**Índices recomendados:**
- `monitor`
- `nome_disciplina`

**Exemplo:**
```json
{
    "_id": "507f1f77bcf86cd799439011",
    "monitor": "507f1f77bcf86cd799439012",
    "nome_disciplina": "Algoritmos e Lógica de Programação",
    "horario": "Segunda-feira, 18:00-20:00",
    "link": "https://meet.google.com/abc-defg",
    "imagem": "monitorias/algoritmos_2024.png",
    "criado_em": "2024-11-20T18:00:00Z"
}
```

---

### Collection: `solicitacoes`

Model Django: `Solicitacao`

```python
{
    "_id": ObjectId,
    # Dados do Aluno (embedding para performance)
    "aluno_id": String,
    "aluno_nome": String,

    # Dados do Monitor (embedding para performance)
    "monitor_id": String,
    "monitor_nome": String,
    "materia_solicitada": String,

    # Dados do Pedido
    "duvida": String (TextField),
    "dia": String,  # Ex: "Segunda, 20/11"
    "horario": String,  # Ex: "18:00"

    # Resposta do Monitor
    "link_meeting": String (URL),
    "status": String,  # PENDENTE | ACEITO | RECUSADO | CONCLUIDO

    "data_criacao": DateTime
}
```

**Índices recomendados:**
- `aluno_id`
- `monitor_id`
- `status`
- `data_criacao`

**Design Note:** Utilizamos **embedding** (denormalização) para `aluno_nome` e `monitor_nome` para otimizar queries de leitura, evitando JOINs desnecessários.

---

### Collection: `contatos_monitor`

Model Django: `ContatoMonitor`

```python
{
    "_id": ObjectId,
    "nomeMonitor": String,
    "emailMonitor": String (Email),
    "disciplina": String,
    "mensagem": String (TextField),
    "criado_em": DateTime
}
```

**Índices recomendados:**
- `emailMonitor`
- `criado_em`

---

## 🔐 Sistema de Autenticação

### Model Customizado: `Usuario`

Configurado em `settings.py`:
```python
AUTH_USER_MODEL = 'app.Usuario'
```

### Tipos de Usuário

| Tipo | Descrição | Acesso |
|------|-----------|--------|
| **ALUNO** | Estudante | - Ver monitorias<br>- Solicitar monitoria<br>- Enviar mensagens<br>- Dashboard de aluno |
| **MONITOR** | Monitor aprovado | - Criar monitorias<br>- Aceitar/recusar solicitações<br>- Ver mensagens<br>- Dashboard de monitor |
| **COORDENADOR** | Administrador | - Acesso total<br>- Aprovar monitores<br>- Gerenciar sistema |

### Fluxo de Cadastro de Monitor

1. Monitor se cadastra (tipo=MONITOR, status_aprovacao=PENDENTE)
2. Coordenador acessa Django Admin
3. Coordenador altera status_aprovacao para APROVADO
4. Monitor pode fazer login e criar monitorias

---

## 📋 API Endpoints (Views)

### Autenticação

| Endpoint | Método | View | Descrição |
|----------|--------|------|-----------|
| `/login/` | GET, POST | Django Auth | Login de usuários |
| `/logout/` | POST | Django Auth | Logout |
| `/register/` | GET, POST | `register` | Cadastro de aluno |
| `/registerMonitor/` | GET, POST | `registerMonitor` | Cadastro de monitor |

### Dashboards

| Endpoint | Método | View | Auth | Descrição |
|----------|--------|------|------|-----------|
| `/dashboardAluno/` | GET | `dashboardAluno` | ✅ | Dashboard do aluno com estatísticas |
| `/dashboardMonitor/` | GET | `dashboardMonitor` | ✅ | Dashboard do monitor com estatísticas |

### Monitorias (CRUD)

| Endpoint | Método | View | Auth | Descrição |
|----------|--------|------|------|-----------|
| `/monitoria/` | GET | `monitoria` | ❌ | Lista todas as monitorias |
| `/adicionarMonitoria/` | GET, POST | `adicionarMonitoria` | ✅ Monitor | Criar nova monitoria |
| `/editarMonitoria/<id>/` | GET, POST | `editar_monitoria` | ✅ Monitor | Editar monitoria |
| `/deletarMonitoria/<id>/` | POST | `deletar_monitoria` | ✅ Monitor | Deletar monitoria |

### Solicitações

| Endpoint | Método | View | Auth | Descrição |
|----------|--------|------|------|-----------|
| `/solicitacoes/` | GET | `listar_solicitacoes` | ✅ | Listar solicitações do usuário |
| `/criarSolicitacao/` | GET, POST | `criar_solicitacao` | ✅ Aluno | Criar nova solicitação |
| `/aceitarSolicitacao/<id>/` | POST | `aceitar_solicitacao` | ✅ Monitor | Aceitar solicitação |
| `/recusarSolicitacao/<id>/` | POST | `recusar_solicitacao` | ✅ Monitor | Recusar solicitação |

### Contato

| Endpoint | Método | View | Auth | Descrição |
|----------|--------|------|------|-----------|
| `/contatoAluno/` | GET, POST | `contatoAluno` | ❌ | Aluno envia mensagem |
| `/contatoMonitor/` | GET, POST | `contatoMonitor` | ❌ | Monitor recebe mensagens |

---

## 📝 Formulários (Forms)

### `RegisterForm`
- **Model**: Usuario
- **Campos**: username, email, first_name, last_name, password1, password2
- **Save override**: Define tipo='ALUNO' automaticamente

### `RegisterMonitorForm`
- **Model**: Usuario
- **Campos**: username, email, first_name, last_name, materia, password1, password2
- **Save override**: Define tipo='MONITOR' e status_aprovacao='PENDENTE'

### `MonitoriaForm`
- **Model**: Monitoria
- **Campos**: nome_disciplina, horario, link, imagem
- **Widget**: ImageField para upload de imagem

### `SolicitacaoForm`
- **Model**: Solicitacao
- **Campos**: materia_solicitada, duvida, dia, horario

### `ContatoMonitorForm`
- **Model**: ContatoMonitor
- **Campos**: nomeMonitor, emailMonitor, disciplina, mensagem

### `ContatoAlunoForm`
- **Tipo**: Form (não ModelForm)
- **Campos**: nomeMonitor, nomeAluno, emailAluno, disciplina, mensagem

---

## 🔒 Controle de Acesso

### Decorators Utilizados

```python
from django.contrib.auth.decorators import login_required

@login_required
def minha_view(request):
    # Usuário precisa estar logado
    pass
```

### Verificação de Tipo de Usuário

```python
if request.user.tipo != 'MONITOR':
    messages.error(request, 'Apenas monitores podem acessar.')
    return redirect('home')
```

---

## 📁 Arquivos de Upload (Media)

### Configuração (`settings.py`)

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

### Estrutura de Diretórios

```
media/
└── monitorias/
    ├── algoritmos_2024.png
    ├── banco_dados.jpg
    └── ...
```

### Upload de Imagens

```python
# No formulário
<form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    {{ form.as_p }}
    <button type="submit">Salvar</button>
</form>

# Na view
form = MonitoriaForm(request.POST, request.FILES)
```

---

## 🧪 Testes

### Criar Dados de Teste

```bash
# Execute o script de população
python popular_dados_teste.py
```

Isso criará:
- 1 Coordenador
- 3 Monitores (aprovados)
- 3 Alunos
- 6 Monitorias
- 4 Solicitações
- 2 Contatos

### Acessar Django Shell

```bash
python manage.py shell
```

```python
from app.models import Usuario, Monitoria, Solicitacao

# Listar todos os monitores
monitores = Usuario.objects.filter(tipo='MONITOR')
for m in monitores:
    print(f"{m.username} - {m.materia}")

# Contar solicitações pendentes
pendentes = Solicitacao.objects.filter(status='PENDENTE').count()
print(f"Solicitações pendentes: {pendentes}")

# Monitorias de um monitor específico
monitor = Usuario.objects.get(username='monitor_algoritmos')
monitorias = Monitoria.objects.filter(monitor=monitor)
```

---

## 🚀 Deploy (Produção)

### Checklist

- [ ] Configurar `DEBUG = False`
- [ ] Definir `ALLOWED_HOSTS`
- [ ] Configurar SECRET_KEY via variável de ambiente
- [ ] Configurar MongoDB Atlas (cloud)
- [ ] Configurar storage para arquivos de media (AWS S3 / Azure)
- [ ] Configurar HTTPS
- [ ] Configurar CORS se necessário
- [ ] Executar `collectstatic`

### Variáveis de Ambiente

Criar arquivo `.env`:

```env
DEBUG=False
SECRET_KEY=sua_chave_secreta_aqui
ALLOWED_HOSTS=seudominio.com,www.seudominio.com
MONGODB_HOST=mongodb+srv://usuario:senha@cluster.mongodb.net
MONGODB_NAME=db_fateconnect
```

---

## 📊 Queries Úteis (MongoDB Shell)

```javascript
// Conectar ao banco
use db_fateconnect

// Listar todos os monitores aprovados
db.usuarios.find({ tipo: "MONITOR", status_aprovacao: "APROVADO" })

// Contar solicitações por status
db.solicitacoes.aggregate([
    { $group: { _id: "$status", count: { $sum: 1 } } }
])

// Monitorias criadas nos últimos 7 dias
db.monitorias.find({
    criado_em: { $gte: new Date(Date.now() - 7*24*60*60*1000) }
})

// Alunos com mais solicitações
db.solicitacoes.aggregate([
    { $group: { _id: "$aluno_nome", total: { $sum: 1 } } },
    { $sort: { total: -1 } },
    { $limit: 10 }
])
```

---

## 🐛 Troubleshooting

### Erro: "No module named 'cgi'"
**Causa**: Python 3.13 sendo usado
**Solução**: Use Python 3.10 via ambiente virtual

### Erro: "djongo.exceptions.MongoConnectionError"
**Causa**: MongoDB não está rodando
**Solução**: `brew services start mongodb-community`

### Erro: "CSRF verification failed"
**Causa**: Token CSRF ausente no formulário
**Solução**: Adicionar `{% csrf_token %}` no form

### Imagens não aparecem
**Causa**: URLs de media não configuradas
**Solução**: Verificar `MEDIA_URL` e `MEDIA_ROOT` em settings.py e urls.py

---

## 📚 Recursos

- [Django Documentation](https://docs.djangoproject.com/)
- [Djongo Documentation](https://nesdis.github.io/djongo/)
- [MongoDB Manual](https://docs.mongodb.com/manual/)
- [Django Auth](https://docs.djangoproject.com/en/3.1/topics/auth/)

---

**Desenvolvido para o projeto FatecConnect** 🎓
