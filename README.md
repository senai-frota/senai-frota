# 🚗 Frota SENAI - Sistema de Gerenciamento de Frotas

Sistema web para gerenciamento de frota de veículos do SENAI.

> **Banco de dados:** este projeto já está configurado para usar **PostgreSQL via Supabase**
> (connection pooler, porta 6543). As credenciais estão no arquivo `.env` na raiz —
> se precisar trocar de projeto Supabase, pegue os novos valores em
> **Project Settings → Database → Connection pooling** e atualize `DB_HOST`, `DB_USER`
> e `DB_PASSWORD` no `.env`.

## 📋 Funcionalidades

- **Autenticação**: Login com matrícula e senha (usuários criados pelo admin)
- **Solicitação de Veículos**: Funcionários solicitam reservas de carros
- **Aprovação**: Administradores aprovam ou negam solicitações
- **Vistoria (Check-in)**: Upload de 5 fotos do estado do veículo
- **Check-out**: Devolução do veículo com vistoria final

## 🚀 Como rodar

```bash
# 1. Clone o repositório
git clone <repo-url>
cd projeto-frota-senai

# 2. Crie o ambiente virtual
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Configure as variáveis de ambiente
cp .env.example .env
# Edite o arquivo .env com suas configurações

# 5. Rode as migrations
python manage.py makemigrations
python manage.py migrate

# 6. Crie o superusuário
python manage.py createsuperuser

# 7. Rode o servidor
python manage.py runserver
```

## 📁 Estrutura do Projeto

```
projeto-frota-senai/
├── config/              # Configurações do projeto Django
├── usuarios/            # Autenticação e perfis
├── veiculos/            # Cadastro de veículos
├── reservas/            # Solicitações e aprovações
├── vistorias/           # Check-in e check-out com fotos
├── media/               # Fotos das vistorias (não versionado)
├── requirements.txt
└── manage.py
```

## 🔐 Variáveis de Ambiente

Crie um arquivo `.env` na raiz:

```env
SECRET_KEY=sua-chave-secreta-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

## 📸 Upload de Fotos

As fotos das vistorias são salvas em `media/vistorias/` na VPS. Apenas o caminho relativo é armazenado no banco de dados.

## 👥 Perfis

- **Funcionário**: Cria solicitações, faz check-in/check-out
- **Administrador**: Cria usuários, aprova/neg solicitações, gerencia veículos
