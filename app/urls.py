<<<<<<< HEAD
# Arquivo: app/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Aqui colocaremos as rotas (login, dashboard, etc) depois.
    # Por enquanto fica vazio para o erro sumir.
]
=======
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('dashboardAluno', views.dashboardAluno, name='dashboardAluno'),
    path('solicitacoes/', views.listar_solicitacoes, name='listar_solicitacoes'),
    path('dashboardMonitor/', views.dashboardMonitor, name='dashboardMonitor'),
    path('adicionarMonitoria/', views.adicionarMonitoria, name='adicionarMonitoria'),
    path('register/', views.register, name='register'),
    path('registerMonitor/', views.registerMonitor, name='registerMonitor'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('monitoria/', views.monitoria, name='monitoria'),
    path('contatoMonitor/', views.contatoMonitor, name='contatoMonitor'),
    path('home/', views.home, name='home'),
    path('contatoAluno/', views.contatoAluno, name='contatoAluno'),
]
>>>>>>> develop
