from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Solicitacao, Monitoria, Usuario, ContatoMonitor
from .forms import (
    MonitoriaForm, RegisterForm, RegisterMonitorForm,
    ContatoMonitorForm, ContatoAlunoForm, SolicitacaoForm, LoginForm
)


def custom_login(request):
    """Login customizado que redireciona baseado no tipo de usuário"""
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)

                # Redirecionar baseado no tipo de usuário
                if user.tipo == 'ALUNO':
                    return redirect('dashboardAluno')
                elif user.tipo == 'MONITOR':
                    return redirect('dashboardMonitor')
                elif user.tipo == 'COORDENADOR':
                    return redirect('admin:index')
                else:
                    return redirect('home')
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


def home(request):
    """Página inicial do site"""
    return render(request, 'home.html')


def register(request):
    """Cadastro de novo Aluno"""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('dashboardAluno')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


def registerMonitor(request):
    """Cadastro de novo Monitor"""
    if request.method == 'POST':
        form = RegisterMonitorForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Cadastro realizado! Aguarde aprovação do coordenador.')
            return redirect('login')
    else:
        form = RegisterMonitorForm()
    return render(request, 'registerMonitor.html', {'form': form})


@login_required
def dashboardAluno(request):
    """Dashboard do Aluno - Exibe monitorias agendadas e histórico"""
    if request.user.tipo != 'ALUNO':
        messages.error(request, 'Acesso negado.')
        return redirect('home')

    # Buscar solicitações do aluno
    solicitacoes = Solicitacao.objects.filter(aluno_id=str(request.user.pk))

    # Implementar busca
    search_query = request.GET.get('search', '')
    if search_query:
        solicitacoes = solicitacoes.filter(materia_solicitada__icontains=search_query)

    # Calcular estatísticas
    total_aulas = Solicitacao.objects.filter(aluno_id=str(request.user.pk), status='CONCLUIDO').count()
    monitorias_agendadas = Solicitacao.objects.filter(aluno_id=str(request.user.pk), status='ACEITO').count()
    proxima_monitoria = Solicitacao.objects.filter(aluno_id=str(request.user.pk), status='ACEITO').order_by('data_criacao').first()

    context = {
        'total_aulas': total_aulas,
        'monitorias_agendadas': monitorias_agendadas,
        'proxima_monitoria': proxima_monitoria,
        'agendamentos': solicitacoes.order_by('-data_criacao'),
        'search_query': search_query
    }
    return render(request, 'dashboardAluno.html', context)


@login_required
def dashboardMonitor(request):
    """Dashboard do Monitor - Exibe monitorias criadas e solicitações recebidas"""
    if request.user.tipo != 'MONITOR':
        messages.error(request, 'Acesso negado.')
        return redirect('home')

    # Buscar monitorias do monitor
    monitorias = Monitoria.objects.filter(monitor=request.user)

    # Buscar solicitações para este monitor
    solicitacoes = Solicitacao.objects.filter(monitor_id=str(request.user.pk))

    # Buscar mensagens de contato enviadas para este monitor
    # Filtra por nome ou email do monitor logado
    duvidas = ContatoMonitor.objects.filter(
        emailMonitor=request.user.email
    ).order_by('-criado_em')[:10]

    # Calcular estatísticas
    total_aulas = solicitacoes.filter(status='CONCLUIDO').count()
    monitorias_agendadas = solicitacoes.filter(status='ACEITO').count()
    proxima_monitoria = solicitacoes.filter(status='ACEITO').order_by('data_criacao').first()

    context = {
        'total_aulas': total_aulas,
        'monitorias_agendadas': monitorias_agendadas,
        'proxima_monitoria': proxima_monitoria,
        'monitorias': monitorias,
        'agendamentos': solicitacoes.order_by('-data_criacao'),
        'duvidas': duvidas
    }
    return render(request, 'dashboardMonitor.html', context)


@login_required
def adicionarMonitoria(request):
    """Monitor adiciona uma nova monitoria"""
    if request.user.tipo != 'MONITOR':
        messages.error(request, 'Apenas monitores podem adicionar monitorias.')
        return redirect('home')

    if request.method == 'POST':
        form = MonitoriaForm(request.POST, request.FILES)
        if form.is_valid():
            monitoria = form.save(commit=False)
            monitoria.monitor = request.user
            monitoria.save()
            messages.success(request, 'Monitoria adicionada com sucesso!')
            return redirect('dashboardMonitor')
    else:
        form = MonitoriaForm()

    return render(request, 'adicionarMonitoria.html', {'form': form})


def monitoria(request):
    """Lista todas as monitorias disponíveis"""
    monitorias = Monitoria.objects.all().order_by('-criado_em')

    # Implementar busca/filtro
    search_query = request.GET.get('search', '')
    if search_query:
        monitorias = monitorias.filter(nome_disciplina__icontains=search_query)

    context = {
        'monitorias': monitorias,
        'search_query': search_query
    }
    return render(request, 'monitoria.html', context)


@login_required
def listar_solicitacoes(request):
    """Lista todas as solicitações de monitoria"""
    if request.user.tipo == 'ALUNO':
        solicitacoes = Solicitacao.objects.filter(aluno_id=str(request.user.pk))
    elif request.user.tipo == 'MONITOR':
        solicitacoes = Solicitacao.objects.filter(monitor_id=str(request.user.pk))
    else:
        solicitacoes = Solicitacao.objects.all()

    return render(request, 'listar_solicitacoes.html', {'solicitacoes': solicitacoes})


@login_required
def criar_solicitacao(request):
    """Aluno cria uma nova solicitação de monitoria"""
    if request.user.tipo != 'ALUNO':
        messages.error(request, 'Apenas alunos podem solicitar monitoria.')
        return redirect('home')

    if request.method == 'POST':
        form = SolicitacaoForm(request.POST)
        if form.is_valid():
            solicitacao = form.save(commit=False)
            solicitacao.aluno_id = str(request.user.pk)
            solicitacao.aluno_nome = request.user.get_full_name() or request.user.username

            # Aqui você precisaria selecionar um monitor - por enquanto deixamos em branco
            # Você pode adicionar lógica para selecionar o monitor baseado na matéria

            solicitacao.save()
            messages.success(request, 'Solicitação enviada com sucesso!')
            return redirect('dashboardAluno')
    else:
        form = SolicitacaoForm()

    return render(request, 'criar_solicitacao.html', {'form': form})


def contatoAluno(request):
    """Aluno envia mensagem para o monitor"""
    if request.method == 'POST':
        form = ContatoAlunoForm(request.POST)
        if form.is_valid():
            # Buscar o email do monitor baseado no nome fornecido
            try:
                # Tentar encontrar o monitor pelo primeiro nome
                nome_busca = form.cleaned_data['nomeMonitor'].split()[0]
                monitor = Usuario.objects.get(
                    first_name__icontains=nome_busca,
                    tipo='MONITOR'
                )
                email_monitor = monitor.email
            except (Usuario.DoesNotExist, Usuario.MultipleObjectsReturned):
                # Se não encontrar ou encontrar múltiplos, usar email genérico
                email_monitor = f"{form.cleaned_data['nomeMonitor'].lower().replace(' ', '.')}@fatec.sp.gov.br"

            # Criar mensagem no banco de dados
            ContatoMonitor.objects.create(
                nomeMonitor=form.cleaned_data['nomeMonitor'],
                emailMonitor=email_monitor,
                disciplina=form.cleaned_data['disciplina'],
                mensagem=f"De: {form.cleaned_data['nomeAluno']} ({form.cleaned_data['emailAluno']})\n\n{form.cleaned_data['mensagem']}"
            )
            messages.success(request, 'Mensagem enviada com sucesso!')
            return redirect('contatoAluno')
    else:
        form = ContatoAlunoForm()

    context = {
        'form_contato': form
    }
    return render(request, 'contatoAluno.html', context)


def contatoMonitor(request):
    """Monitor recebe mensagens dos alunos"""
    if request.method == 'POST':
        form = ContatoMonitorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Mensagem enviada com sucesso!')
            return redirect('contatoMonitor')
    else:
        form = ContatoMonitorForm()

    context = {
        'form_contato': form
    }
    return render(request, 'contatoMonitor.html', context)


@login_required
def editar_monitoria(request, monitoria_id):
    """Monitor edita uma monitoria existente"""
    monitoria = get_object_or_404(Monitoria, _id=monitoria_id, monitor=request.user)

    if request.method == 'POST':
        form = MonitoriaForm(request.POST, request.FILES, instance=monitoria)
        if form.is_valid():
            form.save()
            messages.success(request, 'Monitoria atualizada com sucesso!')
            return redirect('dashboardMonitor')
    else:
        form = MonitoriaForm(instance=monitoria)

    return render(request, 'editar_monitoria.html', {'form': form, 'monitoria': monitoria})


@login_required
def deletar_monitoria(request, monitoria_id):
    """Monitor deleta uma monitoria"""
    monitoria = get_object_or_404(Monitoria, _id=monitoria_id, monitor=request.user)

    if request.method == 'POST':
        monitoria.delete()
        messages.success(request, 'Monitoria deletada com sucesso!')
        return redirect('dashboardMonitor')

    return render(request, 'confirmar_delete.html', {'monitoria': monitoria})


@login_required
def aceitar_solicitacao(request, solicitacao_id):
    """Monitor aceita uma solicitação de monitoria"""
    if request.user.tipo != 'MONITOR':
        messages.error(request, 'Apenas monitores podem aceitar solicitações.')
        return redirect('home')

    try:
        solicitacao = Solicitacao.objects.get(_id=solicitacao_id, monitor_id=str(request.user.pk))
    except Solicitacao.DoesNotExist:
        messages.error(request, 'Solicitação não encontrada ou você não tem permissão para aceitá-la.')
        return redirect('dashboardMonitor')

    if request.method == 'POST':
        # Atualizar campos do formulário
        horario_ajustado = request.POST.get('horario_ajustado')
        link_meeting = request.POST.get('link_meeting')
        observacoes = request.POST.get('observacoes')

        if horario_ajustado:
            solicitacao.horario = horario_ajustado

        if link_meeting:
            solicitacao.link_meeting = link_meeting

        if observacoes:
            solicitacao.observacoes = observacoes

        solicitacao.status = 'ACEITO'
        solicitacao.save()

        messages.success(request, 'Solicitação aceita com sucesso!')
        return redirect('dashboardMonitor')

    return render(request, 'aceitar_solicitacao.html', {'solicitacao': solicitacao})


@login_required
def recusar_solicitacao(request, solicitacao_id):
    """Monitor recusa uma solicitação de monitoria"""
    if request.user.tipo != 'MONITOR':
        messages.error(request, 'Apenas monitores podem recusar solicitações.')
        return redirect('home')

    solicitacao = get_object_or_404(Solicitacao, _id=solicitacao_id, monitor_id=str(request.user.pk))
    solicitacao.status = 'RECUSADO'
    solicitacao.save()
    messages.info(request, 'Solicitação recusada.')
    return redirect('dashboardMonitor')


@login_required
def deletar_solicitacao(request, solicitacao_id):
    """Monitor deleta uma solicitação de monitoria"""
    if request.user.tipo != 'MONITOR':
        messages.error(request, 'Apenas monitores podem deletar solicitações.')
        return redirect('home')

    try:
        solicitacao = Solicitacao.objects.get(_id=solicitacao_id, monitor_id=str(request.user.pk))
    except Solicitacao.DoesNotExist:
        messages.error(request, 'Solicitação não encontrada ou você não tem permissão para deletá-la.')
        return redirect('dashboardMonitor')

    if request.method == 'POST':
        solicitacao.delete()
        messages.success(request, 'Solicitação deletada com sucesso!')
        return redirect('dashboardMonitor')

    return redirect('dashboardMonitor')
