#!/usr/bin/env python
"""
Script para popular o banco de dados com dados de teste
Execute: python popular_dados_teste.py
"""

import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projeto.settings')
django.setup()

from app.models import Usuario, Monitoria, Solicitacao, ContatoMonitor


def criar_usuarios():
    """Criar usuários de teste"""
    print("\n📝 Criando usuários de teste...")

    # Criar Coordenador
    if not Usuario.objects.filter(username='coordenador').exists():
        coordenador = Usuario.objects.create_user(
            username='coordenador',
            email='coordenador@fatec.sp.gov.br',
            password='fatec123',
            first_name='Roberto',
            last_name='Silva',
            tipo='COORDENADOR'
        )
        print(f"✅ Coordenador criado: {coordenador.username}")

    # Criar Monitores
    monitores_data = [
        {
            'username': 'monitor_algoritmos',
            'email': 'algoritmos@fatec.sp.gov.br',
            'first_name': 'Maria',
            'last_name': 'Santos',
            'materia': 'Algoritmos e Lógica de Programação',
            'password': 'fatec123'
        },
        {
            'username': 'monitor_banco',
            'email': 'banco@fatec.sp.gov.br',
            'first_name': 'João',
            'last_name': 'Oliveira',
            'materia': 'Banco de Dados',
            'password': 'fatec123'
        },
        {
            'username': 'monitor_web',
            'email': 'web@fatec.sp.gov.br',
            'first_name': 'Ana',
            'last_name': 'Costa',
            'materia': 'Desenvolvimento Web',
            'password': 'fatec123'
        }
    ]

    monitores = []
    for data in monitores_data:
        if not Usuario.objects.filter(username=data['username']).exists():
            monitor = Usuario.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                tipo='MONITOR',
                materia=data['materia'],
                status_aprovacao='APROVADO'
            )
            monitores.append(monitor)
            print(f"✅ Monitor criado: {monitor.username} - {monitor.materia}")
        else:
            monitor = Usuario.objects.get(username=data['username'])
            monitores.append(monitor)

    # Criar Alunos
    alunos_data = [
        {
            'username': 'pedro_almeida',
            'email': 'pedro@aluno.fatec.sp.gov.br',
            'first_name': 'Pedro',
            'last_name': 'Almeida',
            'password': 'fatec123'
        },
        {
            'username': 'julia_ferreira',
            'email': 'julia@aluno.fatec.sp.gov.br',
            'first_name': 'Julia',
            'last_name': 'Ferreira',
            'password': 'fatec123'
        },
        {
            'username': 'carlos_souza',
            'email': 'carlos@aluno.fatec.sp.gov.br',
            'first_name': 'Carlos',
            'last_name': 'Souza',
            'password': 'fatec123'
        }
    ]

    alunos = []
    for data in alunos_data:
        if not Usuario.objects.filter(username=data['username']).exists():
            aluno = Usuario.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                tipo='ALUNO'
            )
            alunos.append(aluno)
            print(f"✅ Aluno criado: {aluno.username}")
        else:
            aluno = Usuario.objects.get(username=data['username'])
            alunos.append(aluno)

    return monitores, alunos


def criar_monitorias(monitores):
    """Criar monitorias de teste"""
    print("\n📅 Criando monitorias de teste...")

    monitorias_data = [
        {
            'monitor': monitores[0],
            'nome_disciplina': 'Algoritmos e Lógica de Programação',
            'horario': 'Segunda-feira, 18:00-20:00',
            'link': 'https://meet.google.com/abc-defg-hij'
        },
        {
            'monitor': monitores[0],
            'nome_disciplina': 'Estruturas de Dados',
            'horario': 'Quarta-feira, 19:00-21:00',
            'link': 'https://meet.google.com/xyz-abcd-efg'
        },
        {
            'monitor': monitores[1],
            'nome_disciplina': 'Banco de Dados - SQL',
            'horario': 'Terça-feira, 20:00-22:00',
            'link': 'https://meet.google.com/sql-data-base'
        },
        {
            'monitor': monitores[1],
            'nome_disciplina': 'MongoDB e NoSQL',
            'horario': 'Quinta-feira, 18:30-20:30',
            'link': 'https://meet.google.com/mongo-nosql'
        },
        {
            'monitor': monitores[2],
            'nome_disciplina': 'HTML, CSS e JavaScript',
            'horario': 'Sábado, 14:00-16:00',
            'link': 'https://meet.google.com/web-dev-basics'
        },
        {
            'monitor': monitores[2],
            'nome_disciplina': 'React e Django',
            'horario': 'Sábado, 16:00-18:00',
            'link': 'https://meet.google.com/react-django'
        }
    ]

    for data in monitorias_data:
        if not Monitoria.objects.filter(
            monitor=data['monitor'],
            nome_disciplina=data['nome_disciplina']
        ).exists():
            monitoria = Monitoria.objects.create(**data)
            print(f"✅ Monitoria criada: {monitoria.nome_disciplina} - {monitoria.horario}")


def criar_solicitacoes(monitores, alunos):
    """Criar solicitações de teste"""
    print("\n📨 Criando solicitações de teste...")

    solicitacoes_data = [
        {
            'aluno': alunos[0],
            'monitor': monitores[0],
            'materia': 'Algoritmos',
            'duvida': 'Estou com dúvida sobre recursividade, principalmente na implementação de Fibonacci',
            'dia': 'Segunda-feira, 20/11',
            'horario': '18:30',
            'status': 'PENDENTE'
        },
        {
            'aluno': alunos[1],
            'monitor': monitores[1],
            'materia': 'Banco de Dados',
            'duvida': 'Preciso de ajuda para entender JOIN e subconsultas em SQL',
            'dia': 'Terça-feira, 21/11',
            'horario': '20:00',
            'status': 'ACEITO',
            'link_meeting': 'https://meet.google.com/sql-join-help'
        },
        {
            'aluno': alunos[2],
            'monitor': monitores[2],
            'materia': 'Desenvolvimento Web',
            'duvida': 'Como posso integrar Django com React? Qual a melhor forma de fazer a API?',
            'dia': 'Sábado, 25/11',
            'horario': '16:30',
            'status': 'ACEITO',
            'link_meeting': 'https://meet.google.com/django-react-api'
        },
        {
            'aluno': alunos[0],
            'monitor': monitores[1],
            'materia': 'MongoDB',
            'duvida': 'Dúvidas sobre modelagem de dados em MongoDB e quando usar embedding vs referências',
            'dia': 'Quinta-feira, 23/11',
            'horario': '19:00',
            'status': 'CONCLUIDO'
        }
    ]

    for data in solicitacoes_data:
        aluno = data.pop('aluno')
        monitor = data.pop('monitor')

        if not Solicitacao.objects.filter(
            aluno_id=str(aluno.pk),
            monitor_id=str(monitor.pk),
            materia_solicitada=data['materia']
        ).exists():
            solicitacao = Solicitacao.objects.create(
                aluno_id=str(aluno.pk),
                aluno_nome=aluno.get_full_name(),
                monitor_id=str(monitor.pk),
                monitor_nome=monitor.get_full_name(),
                materia_solicitada=data['materia'],
                duvida=data['duvida'],
                dia=data['dia'],
                horario=data['horario'],
                status=data['status'],
                link_meeting=data.get('link_meeting', '')
            )
            print(f"✅ Solicitação criada: {solicitacao.materia_solicitada} - Status: {solicitacao.status}")


def criar_contatos():
    """Criar mensagens de contato de teste"""
    print("\n💬 Criando mensagens de contato de teste...")

    contatos_data = [
        {
            'nomeMonitor': 'Maria Santos',
            'emailMonitor': 'maria.santos@fatec.sp.gov.br',
            'disciplina': 'Algoritmos',
            'mensagem': 'Gostaria de saber os horários disponíveis para monitoria de Algoritmos.'
        },
        {
            'nomeMonitor': 'João Oliveira',
            'emailMonitor': 'joao.oliveira@fatec.sp.gov.br',
            'disciplina': 'Banco de Dados',
            'mensagem': 'Tenho interesse em participar das monitorias de SQL. Como faço para me inscrever?'
        }
    ]

    for data in contatos_data:
        if not ContatoMonitor.objects.filter(
            nomeMonitor=data['nomeMonitor'],
            disciplina=data['disciplina']
        ).exists():
            contato = ContatoMonitor.objects.create(**data)
            print(f"✅ Contato criado: {contato.nomeMonitor} - {contato.disciplina}")


def main():
    """Função principal"""
    print("\n" + "="*60)
    print("🚀 POPULANDO BANCO DE DADOS COM DADOS DE TESTE")
    print("="*60)

    try:
        monitores, alunos = criar_usuarios()
        criar_monitorias(monitores)
        criar_solicitacoes(monitores, alunos)
        criar_contatos()

        print("\n" + "="*60)
        print("✅ BANCO DE DADOS POPULADO COM SUCESSO!")
        print("="*60)
        print("\n📊 Resumo:")
        print(f"   - Usuários: {Usuario.objects.count()}")
        print(f"     • Alunos: {Usuario.objects.filter(tipo='ALUNO').count()}")
        print(f"     • Monitores: {Usuario.objects.filter(tipo='MONITOR').count()}")
        print(f"     • Coordenadores: {Usuario.objects.filter(tipo='COORDENADOR').count()}")
        print(f"   - Monitorias: {Monitoria.objects.count()}")
        print(f"   - Solicitações: {Solicitacao.objects.count()}")
        print(f"   - Contatos: {ContatoMonitor.objects.count()}")

        print("\n🔑 Credenciais de acesso:")
        print("   Coordenador: coordenador / fatec123")
        print("   Monitor 1: monitor_algoritmos / fatec123")
        print("   Monitor 2: monitor_banco / fatec123")
        print("   Monitor 3: monitor_web / fatec123")
        print("   Aluno 1: pedro_almeida / fatec123")
        print("   Aluno 2: julia_ferreira / fatec123")
        print("   Aluno 3: carlos_souza / fatec123")
        print("\n")

    except Exception as e:
        print(f"\n❌ Erro ao popular banco de dados: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
