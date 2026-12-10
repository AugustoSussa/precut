# Precut

Plataforma web de apoio à pré-produção e pós-produção de vídeos online, desenvolvida como Trabalho de Conclusão de Curso de Tecnologia em Análise e Desenvolvimento de Sistemas do Instituto Federal de Goiás (IFG), Câmpus Jataí.

**Autor:** Pedro Augusto Sussa Bastos  
**Orientador:** Flávio de Assis Vilela  
**Ano:** 2026

## Acesso ao sistema

- [Aplicação web](https://precut-1.onrender.com/)
- [API REST](https://precut-smdx.onrender.com)
- [Documentação Swagger](https://precut-smdx.onrender.com/docs)
- [Verificação de saúde da API](https://precut-smdx.onrender.com/health)
- [Código da versão publicada](https://github.com/AugustoSussa/precut/tree/deploy/v6.1)
- [Documentação de implantação](DEPLOY_RENDER_V6_1.md)

Os serviços estão sujeitos à disponibilidade da infraestrutura Render.

## Objetivo

Integrar o gerenciamento de projetos, a edição audiovisual, a transcrição automática e a análise de conteúdo por inteligência artificial em um único ambiente, auxiliando profissionais e criadores de conteúdo na preparação de vídeos para plataformas digitais.

## Funcionalidades

- Cadastro, autenticação e gerenciamento de sessão.
- Criação, listagem, consulta, edição de título, busca e exclusão de projetos vinculados ao usuário.
- Importação de vídeos e áudio MP3.
- Editor de vídeo com timeline interativa e exportação de segmentos em MP4.
- Transcrição automática com marcações temporais e importação/exportação de legendas SRT.
- Identificação de temas centrais, geração de headline, hook, Big Idea, descrição e sugestões de cortes.
- Assistente conversacional contextualizado e revisão dos textos gerados, com persistência das alterações aprovadas.
- Exportação de relatório textual TXT.
- Pesquisa experimental de referências relacionadas ao conteúdo analisado.

O fluxo principal consiste em criar um projeto, importar mídia ou SRT, processar a transcrição, analisar o conteúdo, revisar as sugestões e exportar os materiais selecionados. Projetos contendo apenas áudio ou SRT não oferecem exportação de vídeo sem mídia audiovisual.

## Arquitetura e tecnologias

A aplicação segue uma arquitetura cliente-servidor, com comunicação por API REST e separação entre apresentação, aplicação e persistência.

| Componente | Tecnologia |
|---|---|
| Frontend | Next.js 15, React 19, TypeScript e Tailwind CSS |
| Backend | Python, FastAPI e Pydantic |
| Persistência | SQLAlchemy, SQLite (local) e PostgreSQL (nuvem), psycopg |
| Processamento audiovisual | FFmpeg e ffprobe |
| Transcrição na versão publicada | OpenAI Whisper (whisper-1) |
| Análise textual e assistente | API OpenAI, GPT-4o-mini por padrão |
| Pesquisa experimental | API OpenAI, GPT-4o por padrão |
| Implantação | Render e Docker |
| Testes | pytest, FastAPI TestClient, Vitest e Testing Library |

```mermaid
flowchart TD
    U[Usuário] --> F[Frontend Next.js]
    F -->|HTTPS / REST| B[Backend FastAPI]
    B --> D[(SQLite ou PostgreSQL)]
    B --> M[FFmpeg / arquivos de mídia]
    B --> A[API OpenAI]
```

Nas etapas iniciais do desenvolvimento foram utilizados Whisper local e Llama 3 via Ollama. A versão publicada V6.1 utiliza serviços externos de IA para reduzir os requisitos computacionais da hospedagem.

### Organização do repositório

Estrutura resumida da versão V6.1 (arquivos principais):

```text
precut/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── seguranca.py
│   │   ├── usuarios/  # models, schemas, controller, service, repository
│   │   ├── projetos/  # models, schemas, controller, service, repository
│   │   ├── videos/
│   │   └── ia/
│   ├── tests/
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   └── .env.example
├── frontend/
│   ├── app/projetos/page.tsx
│   ├── lib/
│   │   ├── api.ts
│   │   └── services/projeto_service.ts
│   ├── tests/
│   ├── vitest.config.ts
│   ├── tsconfig.json
│   ├── package.json
│   └── Dockerfile
├── .github/workflows/testes.yml
├── DEPLOY_RENDER_V6_1.md
└── README.md
```


- [frontend/](frontend/): interface web, componentes e integração com a API.
- [backend/app/](backend/app/): módulos de usuários, projetos, vídeos e inteligência artificial.
- [backend/tests/](backend/tests/): testes automatizados do backend.
- [.github/workflows/testes.yml](.github/workflows/testes.yml): integração contínua.
- [DEPLOY_RENDER_V6_1.md](DEPLOY_RENDER_V6_1.md): configuração dos serviços e banco de dados.

Nos módulos de usuários e projetos, os controllers recebem requisições, os services organizam regras de negócio e os repositories realizam operações de persistência. Os módulos de processamento audiovisual e IA também possuem serviços especializados; algumas operações de orquestração e persistência ainda estão concentradas nos controllers.

## Instalação local

Pré-requisitos: Git, Python 3.11 ou 3.12, Node.js 20+, FFmpeg e ffprobe disponíveis no PATH e uma chave da API OpenAI para os recursos de IA da V6.1.

```bash
git clone --branch deploy/v6.1 https://github.com/AugustoSussa/precut.git
cd precut
```

### Backend (Windows / PowerShell)

```powershell
cd backend
py -3.12 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(48))"
```

Edite o arquivo backend/.env com o segredo gerado e a chave OpenAI. Configure OPENAI_TRANSCRIPTION_MODEL=whisper-1 para a versão V6.1. Preserve DATABASE_URL=sqlite:///./precut.db para execução local.

```powershell
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000
```

### Frontend (segundo terminal)

```bash
cd frontend
npm ci
npm run dev
```

- Aplicação: http://localhost:3000
- Swagger: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### Variáveis de ambiente

| Variável | Finalidade |
|---|---|
| SECRET_KEY | Segredo de autenticação |
| DATABASE_URL | Conexão com o banco |
| OPENAI_API_KEY | Credencial privada da API |
| OPENAI_MODEL | Modelo de análise textual |
| OPENAI_SEARCH_MODEL | Modelo de pesquisa |
| OPENAI_TRANSCRIPTION_MODEL | Modelo de transcrição |
| MAX_UPLOAD_MB | Limite de upload |
| PRECUT_UPLOAD_DIR | Diretório de mídia |
| FRONTEND_ORIGINS | Origens permitidas pelo CORS |
| NEXT_PUBLIC_API_URL | Endereço público da API, configurado no frontend |

Consulte [backend/.env.example](backend/.env.example) e [backend/.env.deploy.example](backend/.env.deploy.example). Credenciais reais devem permanecer fora do Git e do frontend.

## API e evidências para avaliação

| Critério | Implementação / evidência |
|---|---|
| Autenticação | [Controller de usuários](backend/app/usuarios/controller.py): cadastro, login, token e identificação da sessão. |
| CRUD | [Controller de projetos](backend/app/projetos/controller.py): POST e GET /projetos/, GET e DELETE /projetos/{id}/. [Repository](backend/app/projetos/repository.py) possui atualização de dados utilizada pelo processamento. PATCH /projetos/{id}/ permite editar o título. |
| Relacionamento | [Repository de projetos](backend/app/projetos/repository.py) filtra listagens por dono_id; o controller utiliza o usuário autenticado e o service verifica permissões. |
| Validação | Schemas Pydantic, validação de cadastro e aceite obrigatório de privacidade; testes de validação da interface. |
| Busca | Pesquisa experimental de referências no módulo de IA. A busca de projetos por título utiliza GET /projetos/?titulo=termo e filtragem no banco por proprietário e título. |
| Feedback | Estados da lista de projetos, mensagens de erro de login e estados de processamento. |
| Camadas | Módulos de usuários e projetos com controller, service e repository; separação parcial nos módulos de IA e mídia. |
| Testes | Suítes backend/frontend e workflow de integração contínua descritos abaixo. |
| Nuvem | Frontend e API no Render, PostgreSQL e Docker; endereços na seção de acesso. |
| Histórico Git | [Histórico de commits da versão publicada](https://github.com/AugustoSussa/precut/commits/deploy/v6.1/). |

## Demonstração da arquitetura e autenticação

O fluxo de criação de projetos percorre:

1. [Tela de projetos](frontend/app/projetos/page.tsx).
2. [Service do frontend](frontend/lib/services/projeto_service.ts).
3. [Cliente HTTP](frontend/lib/api.ts), com token Bearer.
4. [Controller](backend/app/projetos/controller.py): POST /projetos/, validação do schema e usuário autenticado.
5. [Service](backend/app/projetos/service.py): encaminha usuario.id ao repository.
6. [Repository](backend/app/projetos/repository.py): cria o projeto com dono_id e confirma a transação.

A função get_current_user em [seguranca.py](backend/app/seguranca.py) valida o JWT, extrai o identificador do campo sub e recupera o usuário no banco. O proprietário é definido pelo backend, sem necessidade de informar dono_id na requisição. A consulta individual, edição e exclusão verificam a propriedade no service.

### Demonstração pelo Swagger

Acesse [Swagger UI](https://precut-smdx.onrender.com/docs), autentique-se em Authorize e execute POST /projetos/ com:

```json
{"titulo": "Projeto de apresentação"}
```

O resultado esperado é HTTP 201. Abra a tela Meus projetos na mesma conta para verificar a persistência. A documentação Swagger é gerada pelo FastAPI e integra o serviço de backend, sem implantação separada.

## Verificação manual de edição e busca

Na tela Meus projetos, crie dois projetos com títulos distintos, pesquise parte de um título, edite-o pelo ícone de lápis e confirme a persistência após recarregar. Limpe a busca para restaurar a lista. Pela API, confirme que títulos vazios são rejeitados e que outra conta não pode editar nem localizar projetos do primeiro usuário.

## Testes automatizados

### Backend

No ambiente Python do backend:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v tests
```

Para reproduzir o ambiente de CI no PowerShell, antes de executar o pytest, configure `$env:DATABASE_URL="sqlite:///./testes-ci.sqlite3"` e `$env:SECRET_KEY="segredo-exclusivo-ci-precut-com-mais-de-32-caracteres"`. Utilize essas configurações apenas em um terminal de testes, nunca no serviço publicado.

A suíte utiliza SQLite de teste e FastAPI TestClient. Abrange cadastro, aceite de privacidade, autenticação, criação, consulta, exclusão e isolamento entre proprietários de projetos, além de testes unitários de SRT, cortes e referências.

### Frontend

```bash
cd frontend
npm ci
npm install --no-save --package-lock=false vitest@3.2.4 jsdom@26.1.0 @testing-library/react@16.3.0
npx vitest run
npm run build
```

O equivalente ao teste de widget nesta aplicação React é o teste de componente. Os arquivos de teste e a configuração Vitest são excluídos da verificação de tipos do build de produção pelo tsconfig.json; o Vitest continua executando os testes separadamente.

Os testes de componentes utilizam API simulada e cobrem validações de cadastro, erros de login e estados da listagem de projetos. O workflow [testes.yml](.github/workflows/testes.yml) executa as suítes e o build da aplicação. Consulte os [resultados do GitHub Actions](https://github.com/AugustoSussa/precut/actions) para verificar a execução correspondente ao commit avaliado.

## Avaliação acadêmica

A pesquisa adotou abordagem aplicada, exploratória e predominantemente qualitativa, com levantamento bibliográfico, definição de requisitos, desenvolvimento incremental e testes funcionais.

A monografia descreve testes locais, testes funcionais da versão web, validação da exportação de cortes e avaliação qualitativa em ambiente profissional. Esses procedimentos complementam os testes automatizados, sem constituir uma certificação de desempenho, escalabilidade ou disponibilidade.

## Implantação

A versão V6.1 utiliza dois serviços web Docker no Render (frontend e backend) e um banco PostgreSQL. O frontend recebe NEXT_PUBLIC_API_URL durante o build; o backend recebe as credenciais e configurações por variáveis de ambiente.

Consulte o [guia de implantação](DEPLOY_RENDER_V6_1.md) para reproduzir a configuração. O PostgreSQL mantém dados e metadados dos projetos, enquanto os arquivos audiovisuais dependem do armazenamento do serviço de backend.

## Limitações e trabalhos futuros

- Armazenamento de mídia efêmero na configuração sem disco persistente.
- Limitações de CPU, memória e duração de processamento, especialmente na exportação de vídeos longos.
- Resultados de transcrição e análise por IA sujeitos a erros e revisão humana.
- Pesquisa de referências experimental, sem comprovação automática de tendências.
- Aprimoramento da timeline, miniaturas, múltiplas trilhas e armazenamento persistente de mídia.
- Migrações de banco versionadas, fortalecimento da segurança e avaliação de desempenho e escalabilidade.
- Revisão do serviço de transcrição diante de mudanças na disponibilidade dos modelos externos.

## Privacidade e uso responsável

O Precut é um protótipo acadêmico. A versão online envia áudio e conteúdo textual aos serviços externos de IA necessários ao processamento. O cadastro registra o aceite do aviso de privacidade, disponível em /privacidade. A exclusão de um projeto não garante a remoção física de todos os arquivos de mídia.

Utilize somente materiais para os quais possua autorização. A aplicação não possui certificação de conformidade integral com a LGPD.

## Documentação acadêmica

BASTOS, Pedro Augusto Sussa. *Precut: plataforma de apoio à pré-produção e pós-produção de vídeos online*. Trabalho de Conclusão de Curso, Instituto Federal de Goiás, Câmpus Jataí, 2026. Orientação: Flávio de Assis Vilela.

A monografia apresenta a fundamentação teórica, os requisitos funcionais e não funcionais, os diagramas, a metodologia, a descrição da solução, os testes e as conclusões do trabalho.
