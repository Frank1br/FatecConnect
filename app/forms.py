from django import forms
from .models import Monitoria, ContatoMonitor
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class MonitoriaForm(forms.ModelForm):
    class Meta:
        model = Monitoria
        fields = ['nome_disciplina', 'horario', 'link']

class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control mb-2'})

class RegisterForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control mb-2'}))
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Digite seu usuário'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Digite seu e-mail'})
        self.fields['first_name'].widget.attrs.update({'placeholder': 'Digite seu nome'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Digite seu sobrenome'})
        
        if 'password_1' in self.fields:
            self.fields['password_1'].widget.attrs.update({'placeholder': 'Digite sua senha'})
        if 'password_2' in self.fields:
            self.fields['password_2'].widget.attrs.update({'placeholder': 'Confirme sua senha'})

class RegisterMonitorForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control mb-2'}))
    matter_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control mb-2'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name','matter_name']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'Digite seu usuário'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Digite seu e-mail'})
        self.fields['first_name'].widget.attrs.update({'placeholder': 'Digite seu nome'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Digite seu sobrenome'})
        self.fields['matter_name'].widget.attrs.update({'placeholder': 'Digite sua matéria'})
        
        if 'password_1' in self.fields:
            self.fields['password_1'].widget.attrs.update({'placeholder': 'Digite sua senha'})
        if 'password_2' in self.fields:
            self.fields['password_2'].widget.attrs.update({'placeholder': 'Confirme sua senha'})

class LoginForm(AuthenticationForm):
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

class ContatoMonitorForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = ContatoMonitor
        fields = ['nomeMonitor', 'emailMonitor', 'disciplina', 'mensagem']
        widgets = {
            'nomeMonitor': forms.TextInput(attrs={'placeholder': 'Digite seu nome Monitor'}),
            'emailMonitor': forms.EmailInput(attrs={'placeholder': 'Digite seu e-mail'}),
            'disciplina': forms.TextInput(attrs={'placeholder': 'Digite a disciplina ministrada'}),
            'mensagem': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Digite sua mensagem'}),
        }