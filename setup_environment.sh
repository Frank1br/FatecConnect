#!/bin/bash

echo "=========================================="
echo "FatecConnect - Configuração de Ambiente"
echo "=========================================="
echo ""

# Verificar se Homebrew está instalado
if ! command -v brew &> /dev/null; then
    echo "❌ Homebrew não encontrado. Instalando..."
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
else
    echo "✅ Homebrew encontrado"
fi

# Instalar Python 3.10
echo ""
echo "📦 Instalando Python 3.10..."
brew install python@3.10

# Verificar se Python 3.10 foi instalado
if ! command -v python3.10 &> /dev/null; then
    echo "❌ Erro ao instalar Python 3.10"
    exit 1
fi

echo "✅ Python 3.10 instalado: $(python3.10 --version)"

# Criar ambiente virtual
echo ""
echo "🔧 Criando ambiente virtual..."
python3.10 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Atualizar pip
echo ""
echo "📦 Atualizando pip..."
pip install --upgrade pip

# Instalar dependências
echo ""
echo "📦 Instalando dependências do projeto..."
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "✅ Configuração concluída com sucesso!"
echo "=========================================="
echo ""
echo "Para ativar o ambiente virtual no futuro, execute:"
echo "  source venv/bin/activate"
echo ""
echo "Próximos passos:"
echo "  1. python manage.py makemigrations"
echo "  2. python manage.py migrate"
echo "  3. python manage.py createsuperuser"
echo "  4. python manage.py runserver"
echo ""
