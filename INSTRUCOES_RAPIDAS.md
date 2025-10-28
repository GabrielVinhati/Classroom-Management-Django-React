# Instruções Rápidas - StrataSec

## 📋 Pré-requisitos
- Python 3.10+ instalado
- Node.js 20+ instalado
- npm instalado

## 🚀 Passo a Passo

### 1️⃣ BACKEND

Abra um terminal PowerShell na pasta do projeto:

```powershell
# Navegue até a pasta backend
cd backend

# Crie um ambiente virtual Python
python -m venv .venv

# Ative o ambiente virtual
.venv\Scripts\Activate.ps1

# Instale as dependências
pip install -r requirements.txt

# Crie o arquivo .env
Copy-Item .env.example .env

# Execute as migrações do banco de dados
python manage.py makemigrations
python manage.py migrate

# Popule o banco com dados de teste
python scripts/seed_local.py

# Inicie o servidor (mantenha este terminal aberto)
python manage.py runserver
```

O backend estará rodando em: http://localhost:8000

### 2️⃣ FRONTEND

Abra outro terminal PowerShell (deixe o backend rodando):

```powershell
# Navegue até a pasta frontend
cd frontend

# Instale as dependências
npm install

# Inicie o servidor de desenvolvimento
npm run dev
```

O frontend estará rodando em: http://localhost:5173

## ✅ Acessar o Sistema

### Login
1. Abra seu navegador em http://localhost:5173
2. Use as credenciais:

**Admin:**
- Email: admin@teste.com
- Senha: Admin123!

**Aluno:**
- Email: aluno@teste.com
- Senha: Aluno123!

## 🐳 Alternativa: Usar Docker (Opcional)

Se preferir usar Docker:

```powershell
# Na raiz do projeto
docker-compose up --build
```

Isso inicia backend, frontend e banco de dados PostgreSQL.

## 📝 Testes

### Backend
```powershell
cd backend
.venv\Scripts\Activate.ps1
pytest
```

### Frontend
```powershell
cd frontend
npm run test
```

## 🔧 Troubleshooting

### Erro ao instalar dependências Python
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Erro ao ativar venv
Execute no PowerShell (como Administrador):
```powershell
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Erro no frontend
Certifique-se que o Node.js está na versão 20+:
```powershell
node --version
```

## 📚 Documentação Completa

Consulte o arquivo README.md para documentação completa do projeto.

