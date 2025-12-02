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
<<<<<<< HEAD
    path('contatoMonitor/', views.contatoMonitor, name='contatoMonitor'),
=======
    path('home/', views.home, name='home'),
>>>>>>> dc8c72145b2743da323a66b6ffcfbca9a94a65f4
]
