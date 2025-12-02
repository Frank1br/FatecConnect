from django.urls import path
from . import views

urlpatterns = [
    path('dashboardAluno', views.dashboardAluno, name='dashboardAluno'),
    path('solicitacoes/', views.listar_solicitacoes, name='listar_solicitacoes'),
    path('dashboardMonitor/', views.dashboardMonitor, name='dashboardMonitor'),
    path('adicionarMonitoria/', views.adicionarMonitoria, name='adicionarMonitoria'),
]
