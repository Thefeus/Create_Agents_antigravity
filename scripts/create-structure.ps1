# Script de Criação de Estrutura do Projeto
# Uso: .\scripts\create-structure.ps1

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Criação de Estrutura do Projeto" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verifica se está na raiz do projeto
if (-not (Test-Path "doc.md")) {
    Write-Host "❌ Erro: Execute este script na raiz do projeto" -ForegroundColor Red
    exit 1
}

Write-Host "📁 Criando estrutura de diretórios..." -ForegroundColor Yellow

# Backend
New-Item -ItemType Directory -Path "backend/src/agents" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/models" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/routes" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/middleware" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/src/utils" -Force | Out-Null
New-Item -ItemType Directory -Path "backend/tests" -Force | Out-Null

# Frontend
New-Item -ItemType Directory -Path "frontend/src/components" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/src/pages" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/src/hooks" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/src/utils" -Force | Out-Null
New-Item -ItemType Directory -Path "frontend/public" -Force | Out-Null

# Mobile
New-Item -ItemType Directory -Path "mobile/src" -Force | Out-Null
New-Item -ItemType Directory -Path "mobile/android" -Force | Out-Null

# Database
New-Item -ItemType Directory -Path "database/migrations" -Force | Out-Null
New-Item -ItemType Directory -Path "database/seeds" -Force | Out-Null

# Docs
New-Item -ItemType Directory -Path "docs/api" -Force | Out-Null
New-Item -ItemType Directory -Path "docs/user_guides" -Force | Out-Null
New-Item -ItemType Directory -Path "docs/technical" -Force | Out-Null

# Scripts (se não existir)
New-Item -ItemType Directory -Path "scripts" -Force | Out-Null

Write-Host "✓ Estrutura de diretórios criada" -ForegroundColor Green

# Criação de arquivos de configuração

Write-Host "📄 Criando arquivos de configuração..." -ForegroundColor Yellow

# Backend package.json
$backendPackageJson = @"
{
  "name": "inventario-backend",
  "version": "1.0.0",
  "description": "Backend do Sistema de Inventário",
  "main": "src/index.js",
  "scripts": {
    "dev": "nodemon src/index.js",
    "start": "node src/index.js",
    "test": "jest"
  },
  "dependencies": {
    "express": "^4.18.2",
    "pg": "^8.11.3",
    "redis": "^4.6.11",
    "jsonwebtoken": "^9.0.2",
    "bcrypt": "^5.1.1",
    "dotenv": "^16.3.1",
    "cors": "^2.8.5"
  },
  "devDependencies": {
    "nodemon": "^3.0.2",
    "jest": "^29.7.0"
  }
}
"@

$backendPackageJson | Out-File -FilePath "backend/package.json" -Encoding UTF8

# Frontend package.json
$frontendPackageJson = @"
{
  "name": "inventario-frontend",
  "version": "1.0.0",
  "description": "Frontend do Sistema de Inventário",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
    "react-router-dom": "^6.21.0",
    "axios": "^1.6.3"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.1",
    "vite": "^5.0.11",
    "tailwindcss": "^3.4.0",
    "autoprefixer": "^10.4.16",
    "postcss": "^8.4.32"
  }
}
"@

$frontendPackageJson | Out-File -FilePath "frontend/package.json" -Encoding UTF8

# .env.example
$envExample = @"
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/inventario
REDIS_URL=redis://localhost:6379

# JWT
JWT_SECRET=your-secret-key-here
JWT_EXPIRES_IN=24h

# SMS Provider
SMS_API_KEY=your-sms-api-key
SMS_API_SECRET=your-sms-api-secret

# Email
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USER=your-email@gmail.com
EMAIL_PASS=your-email-password

# Server
PORT=3000
NODE_ENV=development
"@

$envExample | Out-File -FilePath "backend/.env.example" -Encoding UTF8

# README principal (se não existir ainda)
if (-not (Test-Path "README.md")) {
    $readmeContent = @"
# Sistema de Controle de Inventário de Equipamentos

Sistema completo de gestão centralizada e distribuída de equipamentos com autenticação segura.

## 📋 Estrutura do Projeto

- **backend/** - API Node.js + Express + PostgreSQL
- **frontend/** - React 19 + Vite + Tailwind CSS
- **mobile/** - React Native Android
- **database/** - Scripts SQL e migrations
- **.agents/** - Agentes de negócio (8 módulos)
- **.rag/** - Base de conhecimento RAG
- **docs/** - Documentação completa

## 🚀 Getting Started

### Pré-requisitos
- Node.js 20+
- PostgreSQL 15+
- Redis 7+

### Backend
\`\`\`powershell
cd backend
npm install
cp .env.example .env
# Configure o .env com suas credenciais
npm run dev
\`\`\`

### Frontend
\`\`\`powershell
cd frontend
npm install
npm run dev
\`\`\`

## 📚 Documentação

- [Especificação Completa](doc.md)
- [Guia de Agentes Antigravity](GUIA_COMPLETO_AGENTES_ANTIGRAVITY.md)
- [Documentação de Agentes](.agents/README.md)
- [Base RAG](.rag/README.md)

## 🤖 Agentes de Negócio

O sistema possui 8 agentes especializados:
1. Equipment Manager - Gestão de equipamentos
2. Request Flow Agent - Fluxo de solicitações
3. Approval Agent - Aprovações multinível
4. Maintenance Agent - Manutenção
5. Notification Agent - Notificações
6. Reporting Agent - Relatórios
7. Audit Agent - Auditoria
8. Auth Agent - Autenticação

## 📊 Roadmap

- **Fase 1 (3 meses):** MVP + Autenticação SMS
- **Fase 2 (3 meses):** Fluxos avançados + Manutenção
- **Fase 3 (3 meses):** Reconhecimento Facial

## 📄 Licença

Proprietário
"@

    $readmeContent | Out-File -FilePath "README.md" -Encoding UTF8
}

Write-Host "✓ Arquivos de configuração criados" -ForegroundColor Green

# Criar arquivo de backend/src/index.js básico
$indexJs = @"
const express = require('express');
const cors = require('cors');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());

// Rotas básicas
app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

app.get('/api/v1', (req, res) => {
  res.json({ 
    message: 'API Sistema de Inventário',
    version: '1.0.0',
    endpoints: [
      '/health',
      '/api/v1/equipamentos',
      '/api/v1/solicitacoes',
      '/api/v1/aprovacoes'
    ]
  });
});

// Start server
app.listen(PORT, () => {
  console.log(\`✅ Servidor rodando em http://localhost:\${PORT}\`);
  console.log(\`📚 API disponível em http://localhost:\${PORT}/api/v1\`);
});
"@

New-Item -ItemType Directory -Path "backend/src" -Force | Out-Null
$indexJs | Out-File -FilePath "backend/src/index.js" -Encoding UTF8

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ✅ Estrutura criada com sucesso!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Estrutura criada:" -ForegroundColor Yellow
Write-Host "  ✓ backend/ (Node.js + Express)" -ForegroundColor Green
Write-Host "  ✓ frontend/ (React + Vite)" -ForegroundColor Green
Write-Host "  ✓ mobile/ (React Native)" -ForegroundColor Green
Write-Host "  ✓ database/ (SQL)" -ForegroundColor Green
Write-Host "  ✓ docs/ (Documentação)" -ForegroundColor Green
Write-Host ""
Write-Host "Próximos passos:" -ForegroundColor Yellow
Write-Host "  1. cd backend && npm install" -ForegroundColor White
Write-Host "  2. cd frontend && npm install" -ForegroundColor White
Write-Host "  3. Configurar .env no backend" -ForegroundColor White
Write-Host "  4. Executar migrations do banco" -ForegroundColor White
Write-Host "  5. npm run dev (em ambos)" -ForegroundColor White
