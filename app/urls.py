from django.urls import path
from . import views

urlpatterns = [
    path('dashboardAluno', views.dashboardAluno, name='dashboardAluno'),
    path('register/', views.register, name='register'),
    path('solicitacoes/', views.listar_solicitacoes, name='listar_solicitacoes'),
]
