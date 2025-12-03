from django.shortcuts import render
from .models import Solicitacao, Monitoria,Monitor
from .forms import MonitoriaForm,RegisterForm, RegisterMonitorForm, ContatoMonitorForm
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages

def dashboardAluno(request):     
    return render(request, 'dashboardAluno.html')

def listar_solicitacoes(request):
    solicitacoes = Solicitacao.objects.all()  
    return render(request, 'listar_solicitacoes.html', {'solicitacoes': solicitacoes})

def dashboardMonitor(request):     
    return render(request, 'dashboardMonitor.html')

def adicionarMonitoria(request):
    if request.method == 'POST':
        form = MonitoriaForm(request.POST)
        if form.is_valid():
            monitor = Monitor.objects.get(user=request.user)
            monitoria = form.save(commit=False)
            monitoria.nome_monitor = monitor.matter_name  
            monitoria.monitor = request.user  
            monitoria.save()

            return redirect('dashboardMonitor')
    else:
        form = MonitoriaForm()

    return render(request, 'adicionarMonitoria.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboardAluno')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def registerMonitor(request):
    if request.method == 'POST':
        form = RegisterMonitorForm(request.POST)
        if form.is_valid():
            user = form.save()
            Monitor.objects.create(
                user=user,
                matter_name=form.cleaned_data['matter_name']
            )
            return redirect('login')
    else:
        form = RegisterMonitorForm()

    return render(request, 'registerMonitor.html', {'form': form})

def monitoria(request):     
    return render(request, 'monitoria.html')

def contatoMonitor(request):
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

def home(request):     
    return render(request, 'home.html')

def contatoAluno(request):
    return render(request, 'contatoAluno.html')
...
