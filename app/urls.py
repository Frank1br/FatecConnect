from django.urls import path
from . import views

urlpatterns = [
    path('dashboardAluno', views.dashboardAluno, name='dashboardAluno'),
    path('solicitacoes/', views.listar_solicitacoes, name='listar_solicitacoes'),
]
