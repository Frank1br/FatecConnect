
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('login/', views.custom_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
    path('registerMonitor/', views.registerMonitor, name='registerMonitor'),
    path('dashboardAluno/', views.dashboardAluno, name='dashboardAluno'),
    path('dashboardMonitor/', views.dashboardMonitor, name='dashboardMonitor'),
    path('adicionarMonitoria/', views.adicionarMonitoria, name='adicionarMonitoria'),
    path('monitoria/', views.monitoria, name='monitoria'),
    path('solicitacoes/', views.listar_solicitacoes, name='listar_solicitacoes'),
    path('contatoAluno/', views.contatoAluno, name='contatoAluno'),
    path('contatoMonitor/', views.contatoMonitor, name='contatoMonitor'),
    path('aceitar_solicitacao/<str:solicitacao_id>/', views.aceitar_solicitacao, name='aceitar_solicitacao'),
    path('recusar_solicitacao/<str:solicitacao_id>/', views.recusar_solicitacao, name='recusar_solicitacao'),
    path('deletar_solicitacao/<str:solicitacao_id>/', views.deletar_solicitacao, name='deletar_solicitacao'),
]

