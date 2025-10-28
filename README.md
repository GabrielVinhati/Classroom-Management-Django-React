# StrataSec - Sistema de Gestão de Sala de Aula

Sistema completo de gestão de sala de aula com backend Django REST Framework e frontend React, seguindo o escopo de requisitos do StrataSec.

## Visão Geral

O StrataSec é uma plataforma completa para gestão de treinamentos, turmas, recursos educacionais e alunos. O sistema implementa regras de acesso baseadas em datas e rótulos (acesso prévio e draft), permitindo que alunos acessem recursos adequados ao status da turma.

### Principais Funcionalidades

- **Painel do Aluno**: Visualização de treinamentos, turmas e recursos disponíveis
- **Regras de Acesso**: Controle automático baseado em datas de início e flags de acesso
- **Tipos de Recurso**: Suporte a vídeos (URL ou arquivo), PDFs e arquivos ZIP
- **Gestão Completa**: CRUD para treinamentos, turmas, recursos, alunos e matrículas
- **Segurança**: Autenticação JWT, permissões granulares, rate limiting

## Arquitetura

```
┌─────────────┐
│   Frontend  │
│   React +   │
│  TypeScript │
└──────┬──────┘
       │ HTTP/REST
       ▼
┌─────────────┐
│   Backend   │
│  Django +   │
│     DRF     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   Banco     │
│  SQLite/    │
│  PostgreSQL │
└─────────────┘
```

### Stack Tecnológica

**Backend:**
- Python 3.10+
- Django 5.x
- Django REST Framework 3.x
- djangorestframework-simplejwt (JWT)
- pytest + pytest-django (testes)

**Frontend:**
- React 18
- TypeScript
- Vite
- TailwindCSS
- shadcn/ui
- React Router
- Axios (com interceptors JWT)
- Vitest + Testing Library (testes)

## Estrutura do Projeto

```
STRATASEC/
├── backend/
│   ├── config/              # Configurações Django
│   ├── core/                # App principal do negócio
│   │   ├── models.py        # Modelos de dados
│   │   ├── serializers/     # Serializers DRF
│   │   ├── views/           # Views e ViewSets
│   │   ├── permissions.py   # Permissões customizadas
│   │   ├── selectors.py     # Queries complexas
│   │   ├── services.py      # Lógica de negócio
│   │   ├── filters.py       # Filtros de busca
│   │   ├── tests/           # Testes automatizados
│   │   └── seeds.py         # Dados de seed
│   ├── scripts/             # Scripts utilitários
│   ├── manage.py
│   ├── requirements.txt
│   └── Makefile
├── frontend/
│   ├── src/
│   │   ├── components/      # Componentes React
│   │   ├── routes/          # Páginas
│   │   ├── lib/             # Utilities (API, auth)
│   │   ├── tests/           # Testes frontend
│   │   └── styles/          # Estilos globais
│   ├── package.json
│   └── vite.config.ts
├── docker-compose.yml
├── Dockerfile.backend
├── Dockerfile.frontend
├── .pre-commit-config.yaml
└── README.md
```

## Requisitos

- Python 3.10+
- Node.js 20+
- npm ou yarn
- PostgreSQL (opcional, SQLite por padrão)

## Instalação Local (Sem Docker)

### Backend

1. Navegue até a pasta backend:

```bash
cd backend
```

2. Crie e ative um ambiente virtual:

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

3. Instale as dependências:

```bash
make install
```

4. Configure as variáveis de ambiente (se necessário):

```bash
# Copie o arquivo de exemplo
cp .env.example .env
# Edite .env se necessário (SQLite já funciona por padrão)
```

5. Execute as migrações:

```bash
make migrate
```

6. Popule o banco de dados:

```bash
make seed
```

7. Execute o servidor:

```bash
make run
```

O backend estará disponível em `http://localhost:8000`

### Frontend

1. Navegue até a pasta frontend (em outro terminal):

```bash
cd frontend
```

2. Instale as dependências:

```bash
npm install
```

3. Execute em modo de desenvolvimento:

```bash
npm run dev
```

O frontend estará disponível em `http://localhost:5173`

## Instalação com Docker

```bash
docker-compose up --build
```

Os serviços estarão disponíveis em:
- Backend: `http://localhost:8000`
- Frontend: `http://localhost:5173`
- PostgreSQL: `localhost:5432`

## Usuários de Teste

Após executar o seed, os seguintes usuários estarão disponíveis:

### Admin
- **Email**: admin@teste.com
- **Senha**: Admin123!
- **Perfil**: Superusuário com acesso total

### Aluno
- **Email**: aluno@teste.com
- **Senha**: Aluno123!
- **Perfil**: Aluno de teste com matrículas em 2 turmas

## Regras de Acesso

O sistema implementa as seguintes regras de acesso para recursos:

### Antes da Data de Início da Turma
- Apenas recursos com `acesso_previo = True` são visíveis
- Recursos normais e drafts são bloqueados

### Após a Data de Início da Turma
- Recursos com `draft = True` são bloqueados
- Recursos com `draft = False` são acessíveis
- Recursos de acesso prévio continuam acessíveis

### Exemplo Prático
- **Turma Futura** (inicia em 7 dias):
  - Recurso A: acesso_previo=True → **VISÍVEL**
  - Recurso B: acesso_previo=False → **BLOQUEADO**
  
- **Turma Iniciada** (iniciou há 10 dias):
  - Recurso C: draft=False → **VISÍVEL**
  - Recurso D: draft=True → **BLOQUEADO**

## Endpoints da API

### Autenticação
- `POST /api/auth/login/` - Obter tokens JWT
- `POST /api/auth/refresh/` - Renovar token de acesso

### Treinamentos
- `GET /api/treinamentos/` - Listar treinamentos
- `POST /api/treinamentos/` - Criar treinamento (admin)
- `GET /api/treinamentos/{id}/` - Detalhes do treinamento
- `PUT /api/treinamentos/{id}/` - Atualizar (admin)
- `DELETE /api/treinamentos/{id}/` - Deletar (admin)

### Turmas
- `GET /api/turmas/` - Listar turmas (filtrado por aluno se não admin)
- `POST /api/turmas/` - Criar turma (admin)
- `PUT /api/turmas/{id}/` - Atualizar (admin)
- `DELETE /api/turmas/{id}/` - Deletar (admin)

### Recursos
- `GET /api/recursos/` - Listar recursos (com filtros de acesso)
- `POST /api/recursos/` - Criar recurso (admin)
- `GET /api/recursos/{id}/` - Detalhes do recurso
- `PUT /api/recursos/{id}/` - Atualizar (admin)
- `DELETE /api/recursos/{id}/` - Deletar (admin)
- `GET /api/downloads/recurso/{id}/` - Download do arquivo

### Painel do Aluno
- `GET /api/painel/` - Dados agregados do aluno (turmas + recursos elegíveis)

### Alunos
- `GET /api/alunos/` - Listar (próprio perfil se aluno)
- `POST /api/alunos/` - Criar (admin)
- `GET /api/alunos/me/` - Próprio perfil
- `PUT /api/alunos/me/` - Atualizar próprio perfil

### Matrículas
- `GET /api/matriculas/` - Listar (próprias se aluno)
- `POST /api/matriculas/` - Criar (admin)

## Testes

### Backend

```bash
cd backend
make test
# ou
pytest
```

### Frontend

```bash
cd frontend
npm run test
```

## Decisões de Segurança

1. **Autenticação JWT**: Tokens de acesso e refresh com expiração configurável
2. **CORS**: Configurado apenas para origem do frontend local
3. **Rate Limiting**: 100 req/h para anônimos, 1000 req/h para usuários autenticados
4. **Permissões Granulares**: IsAdmin, IsAlunoOwner, RecursoAccessPermission
5. **Validação de Upload**: Extensões permitidas e tamanho máximo de 50MB
6. **Sanitização**: Validações em models e serializers
7. **CSRF**: Proteção padrão do Django (não aplicável a JWT, mas presente para admin)

## Conformidade com Regras de Acesso

O sistema implementa as regras de acesso estritamente conforme especificado:

- ✅ Alunos só veem recursos de turmas onde estão matriculados
- ✅ Antes de data_inicio: apenas recursos com acesso_previo=True
- ✅ Após data_inicio: apenas recursos com draft=False
- ✅ Regras aplicadas tanto no backend (selectors) quanto refletidas no frontend
- ✅ Download seguro com verificação de elegibilidade
- ✅ API agregada `/api/painel/` retorna apenas dados elegíveis

## Compatibilidade PostgreSQL

Para usar PostgreSQL em produção:

1. Configure as variáveis no `.env`:
```env
DB_NAME=stratasec_db
DB_USER=stratasec_user
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

2. Use `settings_prod.py`:
```bash
export DJANGO_SETTINGS_MODULE=config.settings_prod
```

3. As migrações são compatíveis com ambos os bancos.

## Empacotamento para Envio

Para gerar um pacote pronto para envio:

```bash
# Limpar caches
find . -type d -name __pycache__ -exec rm -r {} +
find . -type f -name "*.pyc" -delete
find . -type d -name ".pytest_cache" -exec rm -r {} +

# Executar testes
cd backend && pytest
cd ../frontend && npm run test

# Build do frontend
cd frontend && npm run build

# Criar ZIP
cd ..
zip -r stratasec.zip . -x "node_modules/*" ".venv/*" "*.pyc" "__pycache__/*" ".git/*"
```

## Dúvidas e Próximos Passos

### Funcionalidades Implementadas
- ✅ Backend completo com Django + DRF
- ✅ Frontend React + TypeScript + TailwindCSS
- ✅ Autenticação JWT
- ✅ Regras de acesso por datas e flags
- ✅ Tipos de recurso (vídeo, PDF, ZIP)
- ✅ Painel do aluno agregado
- ✅ Testes automatizados
- ✅ Docker compose
- ✅ Seeds de dados
- ✅ README completo

### Possíveis Melhorias
- [ ] Área administrativa completa no frontend
- [ ] Upload de arquivos via interface web
- [ ] Notificações em tempo real
- [ ] Relatórios e dashboards
- [ ] Exportação de dados
- [ ] Integração com serviços de vídeo
- [ ] Mobile app

### Observações
- O projeto não possui comentários no código conforme solicitado
- Todos os arquivos de configuração estão presentes
- O sistema está pronto para uso local e pode ser facilmente adaptado para produção
- A arquitetura permite escalabilidade horizontal

## Licença

MIT License - veja arquivo LICENSE para detalhes.

