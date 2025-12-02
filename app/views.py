from django.shortcuts import render
from .models import Solicitacao, Monitoria,Monitor
from .forms import MonitoriaForm,RegisterForm, RegisterMonitorForm
from django.shortcuts import render, redirect
from django.contrib.auth import login

def dashboardAluno(request):     
    return render(request, 'dashboardAluno.html')

def listar_solicitacoes(request):
    solicitacoes = Solicitacao.objects.all()  
    return render(request, 'listar_solicitacoes.html', {'solicitacoes': solicitacoes})

def dashboardMonitor(request):     
    return render(request, 'dashboardMonitor.html')

def adicionarMonitoria(request):     
    return render(request, 'adicionarMonitoria.html')


def adicionar_monitoria(request):
    if request.method == 'POST':
        form = MonitoriaForm(request.POST)
        if form.is_valid():
            monitoria = form.save(commit=False)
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

def home(request):     
    return render(request, 'home.html')
