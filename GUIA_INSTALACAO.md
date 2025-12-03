# 🚀 Guia de Instalação - FatecConnect

## ⚠️ Problema Identificado

O projeto utiliza **Django 3.1.12** (exigido pelo Djongo 1.3.7) que não é compatível com **Python 3.13**.
Os módulos `cgi` e `distutils` foram removidos no Python 3.13.

## ✅ Solução

Instalar **Python 3.10** e criar um ambiente virtual isolado.

---

## 📋 Opção 1: Instalação Automática (RECOMENDADO)

Execute o script de instalação automática:

```bash
./setup_environment.sh
```

Isso irá:
- ✅ Instalar Python 3.10 via Homebrew
- ✅ Criar ambiente virtual com Python 3.10
- ✅ Instalar todas as dependências
- ✅ Configurar o projeto

---

## 📋 Opção 2: Instalação Manual

### 1. Instalar Python 3.10

```bash
# Instalar via Homebrew
brew install python@3.10

# Verificar instalação
python3.10 --version
```

### 2. Criar Ambiente Virtual

```bash
# Criar ambiente virtual com Python 3.10
python3.10 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Você verá (venv) no início do prompt quando ativado
```

### 3. Instalar Dependências

```bash
# Atualizar pip
pip install --upgrade pip

# Instalar dependências do projeto
pip install -r requirements.txt
```

---

## 🗄️ Configurar Banco de Dados MongoDB

### 1. Verificar se MongoDB está rodando

```bash
# Verificar processo
pgrep mongod

# Se não estiver rodando, inicie:
brew services start mongodb-community
```

### 2. Criar Migrations

```bash
python manage.py makemigrations
```

### 3. Aplicar Migrations

```bash
python manage.py migrate
```

### 4. Criar Superusuário (Admin)

```bash
python manage.py createsuperuser
```

Preencha:
- Username: (seu usuário)
- Email: (seu email)
- Password: (sua senha)
- Tipo: COORDENADOR

---

## 🎯 Executar o Projeto

### Iniciar Servidor

```bash
python manage.py runserver
```

### Acessar o Sistema

- **Home**: http://localhost:8000/
- **Admin**: http://localhost:8000/admin/
- **Login**: http://localhost:8000/login/
- **Cadastro Aluno**: http://localhost:8000/register/
- **Cadastro Monitor**: http://localhost:8000/registerMonitor/

---

## 📊 Estrutura do Banco de Dados

Após as migrations, o MongoDB terá as seguintes collections:

```
db_fateconnect/
├── usuarios             # Alunos, Monitores e Coordenadores
├── solicitacoes         # Pedidos de monitoria
├── monitorias           # Horários de monitoria disponíveis
└── contatos_monitor     # Mensagens para monitores
```

---

## 🔄 Comandos Úteis

### Ativar ambiente virtual (sempre que abrir o terminal)
```bash
source venv/bin/activate
```

### Desativar ambiente virtual
```bash
deactivate
```

### Criar nova migration
```bash
python manage.py makemigrations
```

### Aplicar migrations
```bash
python manage.py migrate
```

### Rodar servidor
```bash
python manage.py runserver
```

### Acessar shell do Django
```bash
python manage.py shell
```

### Criar dados de teste
```bash
python manage.py shell
```

Depois execute:
```python
from app.models import Usuario

# Criar aluno de teste
aluno = Usuario.objects.create_user(
    username='aluno_teste',
    email='aluno@teste.com',
    password='senha123',
    first_name='João',
    last_name='Silva',
    tipo='ALUNO'
)

# Criar monitor de teste
monitor = Usuario.objects.create_user(
    username='monitor_teste',
    email='monitor@teste.com',
    password='senha123',
    first_name='Maria',
    last_name='Santos',
    tipo='MONITOR',
    materia='Algoritmos',
    status_aprovacao='APROVADO'
)

print("✅ Usuários de teste criados!")
```

---

## 🐛 Solução de Problemas

### Erro: "ModuleNotFoundError: No module named 'cgi'"
**Causa**: Está usando Python 3.13 ao invés de Python 3.10
**Solução**: Certifique-se de que o ambiente virtual está ativado (`source venv/bin/activate`)

### Erro: MongoDB connection failed
**Causa**: MongoDB não está rodando
**Solução**: `brew services start mongodb-community`

### Erro: "No module named 'PIL'"
**Causa**: Pillow não foi instalado
**Solução**: `pip install Pillow`

### Erro ao fazer upload de imagem
**Causa**: Pasta media não existe
**Solução**:
```bash
mkdir -p media/monitorias
```

---

## 📁 Estrutura do Projeto

```
FatecConnect/
├── app/                        # Aplicação principal
│   ├── models.py              # Models com Djongo
│   ├── views.py               # Views (CRUD completo)
│   ├── forms.py               # Formulários
│   ├── urls.py                # URLs da app
│   └── templates/             # Templates HTML
├── projeto/                    # Configurações Django
│   ├── settings.py            # Configurações (MongoDB)
│   └── urls.py                # URLs principais
├── media/                      # Arquivos de upload (criar)
├── staticfiles/               # Arquivos estáticos (criar)
├── venv/                      # Ambiente virtual
├── manage.py                  # Script Django
├── requirements.txt           # Dependências
├── setup_environment.sh       # Script de instalação
└── GUIA_INSTALACAO.md         # Este guia
```

---

## 📝 Models Disponíveis

### Usuario
- **Tipos**: ALUNO, MONITOR, COORDENADOR
- **Campos**: username, email, tipo, materia (só monitor), status_aprovacao

### Monitoria
- **Campos**: monitor, nome_disciplina, horario, link, imagem (opcional)

### Solicitacao
- **Campos**: aluno_id, monitor_id, materia_solicitada, duvida, dia, horario, link_meeting, status
- **Status**: PENDENTE, ACEITO, RECUSADO, CONCLUIDO

### ContatoMonitor
- **Campos**: nomeMonitor, emailMonitor, disciplina, mensagem

---

## 🎓 Próximos Passos

1. ✅ Configurar ambiente (este guia)
2. 🔄 Criar migrations e popular banco
3. 🎨 Ajustar templates conforme necessário
4. 🧪 Testar funcionalidades
5. 🚀 Deploy (produção)

---

## 📞 Suporte

Se encontrar problemas, verifique:
1. Ambiente virtual está ativado?
2. MongoDB está rodando?
3. Dependências instaladas corretamente?
4. Python 3.10 sendo usado? (`python --version`)

---

**Desenvolvido com Django + Djongo + MongoDB** 🐍🍃
