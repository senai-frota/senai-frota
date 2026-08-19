#!/bin/bash
# Script de setup do projeto Frota SENAI

echo "🚀 Iniciando setup do projeto Frota SENAI..."

# Verifica se está no diretório correto
if [ ! -f "manage.py" ]; then
    echo "❌ Erro: manage.py não encontrado. Execute este script na raiz do projeto."
    exit 1
fi

# Cria ambiente virtual se não existir
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativa ambiente virtual
echo "⚡ Ativando ambiente virtual..."
source venv/bin/activate

# Instala dependências
echo "📥 Instalando dependências..."
pip install --upgrade pip
pip install -r requirements.txt

# Cria arquivo .env se não existir
if [ ! -f ".env" ]; then
    echo "📝 Criando arquivo .env..."
    cp .env.example .env
    echo "⚠️  Edite o arquivo .env com suas configurações antes de rodar!"
fi

# Cria diretórios necessários
mkdir -p media/vistorias
mkdir -p media/veiculos
mkdir -p staticfiles

# Roda migrations
echo "🗄️  Rodando migrations..."
python manage.py makemigrations
python manage.py migrate

# Cria superusuário (interativo)
echo "👤 Crie o superusuário (admin):"
python manage.py createsuperuser

echo ""
echo "✅ Setup concluído!"
echo ""
echo "Para rodar o servidor:"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "Acesse o admin em: http://127.0.0.1:8000/admin/"
