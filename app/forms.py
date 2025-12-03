from django import forms
from .models import Monitoria, ContatoMonitor, Usuario, Solicitacao
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class BootstrapFormMixin:
    """Mixin para adicionar classes Bootstrap automaticamente em todos os campos"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control mb-2'})


class RegisterForm(BootstrapFormMixin, UserCreationForm):
    """Formulário de cadastro de Aluno"""
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control mb-2'}))

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'first_name', 'last_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Digite seu usuário'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Digite seu e-mail'})
        self.fields['first_name'].widget.attrs.update({'placeholder': 'Digite seu nome'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Digite seu sobrenome'})

        if 'password1' in self.fields:
            self.fields['password1'].widget.attrs.update({'placeholder': 'Digite sua senha'})
        if 'password2' in self.fields:
            self.fields['password2'].widget.attrs.update({'placeholder': 'Confirme sua senha'})

    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo = 'ALUNO'
        if commit:
            user.save()
        return user


class RegisterMonitorForm(BootstrapFormMixin, UserCreationForm):
    """Formulário de cadastro de Monitor"""
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control mb-2'}))
    materia = forms.CharField(
        max_length=100,
        label='Matéria',
        widget=forms.TextInput(attrs={'class': 'form-control mb-2', 'placeholder': 'Digite sua matéria'})
    )

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'first_name', 'last_name', 'materia']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Digite seu usuário'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Digite seu e-mail'})
        self.fields['first_name'].widget.attrs.update({'placeholder': 'Digite seu nome'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Digite seu sobrenome'})

        if 'password1' in self.fields:
            self.fields['password1'].widget.attrs.update({'placeholder': 'Digite sua senha'})
        if 'password2' in self.fields:
            self.fields['password2'].widget.attrs.update({'placeholder': 'Confirme sua senha'})

    def save(self, commit=True):
        user = super().save(commit=False)
        user.tipo = 'MONITOR'
        user.materia = self.cleaned_data.get('materia')
        user.status_aprovacao = 'PENDENTE'
        if commit:
            user.save()
        return user


class LoginForm(AuthenticationForm):
    """Formulário de Login"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Digite seu usuário'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Digite sua senha'
        })


class MonitoriaForm(forms.ModelForm):
    """Formulário para Monitor adicionar horários de monitoria"""
    imagem = forms.ImageField(required=False, label='Imagem (Opcional)')

    class Meta:
        model = Monitoria
        fields = ['nome_disciplina', 'horario', 'link', 'imagem']
        widgets = {
            'nome_disciplina': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Algoritmos e Lógica de Programação'}),
            'horario': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Segunda-feira, 18:00'}),
            'link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'Cole o link da reunião'}),
        }


class SolicitacaoForm(forms.ModelForm):
    """Formulário para Aluno solicitar monitoria"""
    class Meta:
        model = Solicitacao
        fields = ['materia_solicitada', 'duvida', 'dia', 'horario']
        widgets = {
            'materia_solicitada': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Banco de Dados'}),
            'duvida': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descreva sua dúvida'}),
            'dia': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Segunda, 20/11'}),
            'horario': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 18:00'}),
        }


class ContatoMonitorForm(BootstrapFormMixin, forms.ModelForm):
    """Formulário para contato com Monitor"""
    class Meta:
        model = ContatoMonitor
        fields = ['nomeMonitor', 'emailMonitor', 'disciplina', 'mensagem']
        widgets = {
            'nomeMonitor': forms.TextInput(attrs={'placeholder': 'Digite seu nome'}),
            'emailMonitor': forms.EmailInput(attrs={'placeholder': 'Digite seu e-mail'}),
            'disciplina': forms.TextInput(attrs={'placeholder': 'Digite a disciplina ministrada'}),
            'mensagem': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Digite sua mensagem'}),
        }


class ContatoAlunoForm(BootstrapFormMixin, forms.Form):
    """Formulário para Aluno enviar mensagem ao Monitor"""
    nomeMonitor = forms.CharField(
        max_length=100,
        label='Nome do Monitor',
        widget=forms.TextInput(attrs={'placeholder': 'Digite o nome do monitor'})
    )
    nomeAluno = forms.CharField(
        max_length=100,
        label='Seu Nome',
        widget=forms.TextInput(attrs={'placeholder': 'Digite seu nome'})
    )
    emailAluno = forms.EmailField(
        label='Seu E-mail',
        widget=forms.EmailInput(attrs={'placeholder': 'Digite seu e-mail'})
    )
    disciplina = forms.CharField(
        max_length=100,
        label='Disciplina',
        widget=forms.TextInput(attrs={'placeholder': 'Digite a disciplina'})
    )
    mensagem = forms.CharField(
        label='Mensagem',
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Digite sua mensagem'})
    )
