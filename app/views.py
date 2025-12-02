
from django.shortcuts import render, redirect
from .models import Solicitacao, Monitor
from .forms import RegisterForm, RegisterMonitorForm
from django.contrib.auth import login



def dashboardAluno(request):     
    return render(request, 'dashboardAluno.html')

def listar_solicitacoes(request):
    solicitacoes = Solicitacao.objects.all()  
    return render(request, 'listar_solicitacoes.html', {'solicitacoes': solicitacoes})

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
