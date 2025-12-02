from django.shortcuts import render
from .models import Solicitacao, Monitoria
from .forms import MonitoriaForm
from django.shortcuts import render, redirect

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
