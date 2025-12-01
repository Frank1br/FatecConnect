
from django.shortcuts import render, redirect
from .models import Solicitacao
from .forms import registerForm


def dashboardAluno(request):     
    return render(request, 'dashboardAluno.html')

def listar_solicitacoes(request):
    solicitacoes = Solicitacao.objects.all()  
    return render(request, 'listar_solicitacoes.html', {'solicitacoes': solicitacoes})

def register(request):
    if request.method == 'POST':
        form = registerForm(request.POST)
        if form.is_valid():
            user = form.save()
            register(request, user)
            return redirect('dashboardAluno')
    else:
        form = registerForm()
    return render(request, 'register.html', {'form': form})

