# Setup Completo do Projeto
# Uso: .\scripts\setup.ps1 [-SkipNpm]

param(
    [switch]$SkipNpm = $false
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Setup Completo do Projeto" -ForegroundColor Cyan
Write-Host "  Sistema de Inventário v1.0" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$startTime = Get-Date

# Passo 1: Criar estrutura
Write-Host "🔧 Passo 1/4: Criando estrutura..." -ForegroundColor Yellow
& .\scripts\create-structure.ps1

# Passo 2: Instalar dependências
if (-not $SkipNpm) {
    Write-Host ""
    Write-Host "📦 Passo 2/4: Instalando dependências..." -ForegroundColor Yellow
    
    Write-Host "  → Backend (Node.js)..." -ForegroundColor Cyan
    Push-Location backend
    npm install --silent
    if ($LASTEXITCODE -eq 0) {
        Write-Host "    ✓ Backend OK" -ForegroundColor Green
    }
    else {
        Write-Host "    ✗ Erro no backend" -ForegroundColor Red
    }
    Pop-Location
    
    Write-Host "  → Frontend (React)..." -ForegroundColor Cyan
    Push-Location frontend
    npm install --silent
    if ($LASTEXITCODE -eq 0) {
        Write-Host "    ✓ Frontend OK" -ForegroundColor Green
    }
    else {
        Write-Host "    ✗ Erro no frontend" -ForegroundColor Red
    }
    Pop-Location
    
}
else {
    Write-Host ""
    Write-Host "⏭️  Passo 2/4: Instalação pulada (--SkipNpm)" -ForegroundColor Yellow
}

# Passo 3: Validar estrutura
Write-Host ""
Write-Host "🔍 Passo 3/4: Validando configuração..." -ForegroundColor Yellow

$validation = @{
    "doc.md (Spec)"                        = Test-Path "doc.md"
    "GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md" = Test-Path "GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md"
    "Backend package.json"                 = Test-Path "backend/package.json"
    "Backend src/index.js"                 = Test-Path "backend/src/index.js"
    "Frontend package.json"                = Test-Path "frontend/package.json"
    "README.md"                            = Test-Path "README.md"
    ".agents/ (8 agentes)"                 = Test-Path ".agents"
    ".rag/ (Base conhecimento)"            = Test-Path ".rag"
    "scripts/ (Automação)"                 = Test-Path "scripts"
}

$allValid = $true
foreach ($item in $validation.GetEnumerator()) {
    if ($item.Value) {
        Write-Host "  ✓ $($item.Key)" -ForegroundColor Green
    }
    else {
        Write-Host "  ✗ $($item.Key)" -ForegroundColor Red
        $allValid = $false
    }
}

# Passo 4: Relatório final
Write-Host ""
Write-Host "📊 Passo 4/4: Gerando relatório..." -ForegroundColor Yellow

$endTime = Get-Date
$duration = ($endTime - $startTime).TotalSeconds

$report = @"

========================================
  Relatório de Setup
========================================

Status: $(if ($allValid) { "✅ SUCESSO" } else { "⚠️ COM PROBLEMAS" })
Duração: $([math]::Round($duration, 2))s

Estrutura Criada:
  • Backend (Node.js + Express + PostgreSQL)
  • Frontend (React 19 + Vite + Tailwind)
  • Mobile (React Native Android)
  • Database (PostgreSQL migrations)
  • 8 Agentes de Negócio (.agents/)
  • Base RAG (.rag/)
  • Scripts de automação

Próximos Passos:
  1. Configurar .env:
     cd backend && cp .env.example .env

  2. Rodar backend:
     cd backend && npm run dev

  3. Rodar frontend (novo terminal):
     cd frontend && npm run dev

  4. Acessar:
     Backend:  http://localhost:3000
     Frontend: http://localhost:5173

Documentação:
  • doc.md - Especificação completa
  • GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md
  • .agents/README.md
  • .rag/README.md

========================================
"@

Write-Host $report -ForegroundColor $(if ($allValid) { "Green" } else { "Yellow" })

# Salvar relatório
$report | Out-File -FilePath "SETUP_REPORT.txt" -Encoding UTF8
Write-Host "📄 Relatório salvo em: SETUP_REPORT.txt" -ForegroundColor Cyan
