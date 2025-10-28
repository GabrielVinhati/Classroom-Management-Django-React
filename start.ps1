Write-Host "=== StrataSec - Inicializando Projeto ===" -ForegroundColor Cyan

Write-Host "`n[1/4] Configurando Backend..." -ForegroundColor Yellow
cd backend

if (-not (Test-Path ".venv")) {
    Write-Host "Criando ambiente virtual..." -ForegroundColor Gray
    python -m venv .venv
}

Write-Host "Ativando ambiente virtual..." -ForegroundColor Gray
& .\.venv\Scripts\Activate.ps1

Write-Host "Instalando dependências Python..." -ForegroundColor Gray
pip install -q -r requirements.txt

if (-not (Test-Path ".env")) {
    Write-Host "Criando arquivo .env..." -ForegroundColor Gray
    Copy-Item .env.example .env
}

Write-Host "Executando migrações..." -ForegroundColor Gray
python manage.py makemigrations -q
python manage.py migrate -q

Write-Host "Populando banco de dados..." -ForegroundColor Gray
python scripts/seed_local.py

Write-Host "`n[2/4] Configurando Frontend..." -ForegroundColor Yellow
cd ..\frontend

if (-not (Test-Path "node_modules")) {
    Write-Host "Instalando dependências Node.js (isso pode demorar alguns minutos)..." -ForegroundColor Gray
    npm install
}

Write-Host "`n[3/4] Iniciando Backend..." -ForegroundColor Green
cd ..\backend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; .\.venv\Scripts\Activate.ps1; python manage.py runserver" -WindowStyle Normal

Start-Sleep -Seconds 3

Write-Host "`n[4/4] Iniciando Frontend..." -ForegroundColor Green
cd ..\frontend
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$PWD'; npm run dev" -WindowStyle Normal

Write-Host "`n=== Projeto Iniciado com Sucesso! ===" -ForegroundColor Green
Write-Host "`nBackend: http://localhost:8000" -ForegroundColor Cyan
Write-Host "Frontend: http://localhost:5173" -ForegroundColor Cyan
Write-Host "`nCredenciais:" -ForegroundColor Yellow
Write-Host "  Admin: admin@teste.com / Admin123!" -ForegroundColor White
Write-Host "  Aluno: aluno@teste.com / Aluno123!" -ForegroundColor White
Write-Host "`nPressione qualquer tecla para fechar..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

