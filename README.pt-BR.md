# Claude Code Crypto Lab

Idioma: [English (default)](README.md) | **Português (Brasil)**

Repositório de exemplo para treinar e demonstrar o uso do **Anthropic Claude Code no terminal, no VS Code e em fluxos agentic de desenvolvimento**, usando como tema um sistema educacional de análise de portfólio de criptoativos.

> **Aviso importante:** este projeto é técnico e educacional. Ele não fornece recomendação de investimento, não promete retorno, não substitui consultoria financeira e não deve ser usado para tomada real de decisão financeira.

## O que este repositório demonstra

Este repositório foi montado para servir como uma base prática de treinamento. Ele inclui uma aplicação Python real, testes, documentação, prompts e configurações do Claude Code para demonstrar:

| Funcionalidade                 | Onde está no repositório                             | Como usar                                                      |
| ------------------------------ | ---------------------------------------------------- | -------------------------------------------------------------- |
| Claude Code via CLI            | `docs/claude-code-playbook.md`                       | Abrir o terminal na raiz e executar `claude`                   |
| Claude Code no VS Code         | `.vscode/` e `docs/vscode-cli-guide.md`              | Abrir a pasta no VS Code e usar terminal integrado/sidebar     |
| Memória de projeto             | `CLAUDE.md`                                          | Lido automaticamente pelo Claude Code ao iniciar sessão        |
| Explore → Plan → Code → Commit | `docs/claude-code-playbook.md` e `examples/prompts/` | Usar Plan Mode antes de editar código                          |
| Context management             | `docs/claude-code-playbook.md`                       | Comandos `/context`, `/compact`, `/clear`                      |
| Subagents                      | `.claude/agents/`                                    | Pedir revisão, teste, segurança ou análise de domínio          |
| Skills/slash commands          | `.claude/skills/`                                    | Invocar `/crypto-feature-plan`, `/portfolio-risk-review`, etc. |
| Hooks determinísticos          | `.claude/settings.json` e `.claude/hooks/`           | Bloqueio de comandos perigosos, auditoria e formatação         |
| MCP local                      | `.mcp.json` e `scripts/mcp_crypto_server.py`         | Expor ferramentas de domínio para o Claude Code                |
| Permissões                     | `.claude/settings.json`                              | Allow/deny de comandos comuns e perigosos                      |
| Observabilidade                | `docs/otel-telemetry.md`                             | Exemplo de variáveis para OpenTelemetry                        |
| CI/CD                          | `.github/workflows/ci.yml`                           | Lint, type-check e testes no GitHub Actions                    |
| App Python                     | `src/crypto_claude_lab/`                             | CLI e API FastAPI para análise educacional de portfólio        |

## Visão rápida da aplicação

A aplicação calcula uma análise simples de portfólio de criptoativos com base em dados estáticos de exemplo. Ela demonstra uma arquitetura limpa o suficiente para Claude Code explorar, alterar, testar e revisar.

### Funcionalidades da aplicação

- leitura de portfólio em JSON;
- cálculo de valor por posição;
- cálculo de alocação percentual;
- regras simples de risco;
- classificação de risco educacional;
- geração de relatório Markdown;
- API FastAPI;
- CLI com Typer;
- testes automatizados com Pytest.

## Estrutura do projeto

```text
claude-code-crypto-lab/
├── .claude/
│   ├── agents/                  # Subagents especializados
│   ├── hooks/                   # Scripts determinísticos chamados por hooks
│   ├── skills/                  # Skills invocáveis por /nome-da-skill
│   ├── commands/                # Compatibilidade com comandos customizados antigos
│   └── settings.json            # Hooks, permissões e configurações do projeto
├── .github/workflows/ci.yml     # Pipeline de validação
├── .vscode/                     # Configuração de VS Code, tasks e debug
├── data/                        # Portfólio e política de ativos de exemplo
├── docs/                        # Guias de uso do Claude Code e arquitetura
├── examples/prompts/            # Prompts prontos para treinar Claude Code
├── scripts/                     # Scripts auxiliares e servidor MCP local
├── src/crypto_claude_lab/       # Código da aplicação
├── tests/                       # Testes automatizados
├── CLAUDE.md                    # Memória do projeto para Claude Code
├── .mcp.json                    # Configuração MCP project-scope
├── pyproject.toml               # Dependências e ferramentas Python
└── Makefile                     # Atalhos de desenvolvimento
```

## Pré-requisitos

- Python 3.11+
- Git
- Claude Code instalado e autenticado
- VS Code, se quiser testar a integração de IDE

### Instalar Claude Code

Consulte a documentação oficial da Anthropic para o método atualizado. No momento em que este exemplo foi criado, os comandos comuns eram:

```bash
# macOS, Linux, WSL
curl -fsSL https://claude.ai/install.sh | bash

# Windows PowerShell
irm https://claude.ai/install.ps1 | iex

# Homebrew
brew install --cask claude-code
```

Depois da instalação:

```bash
claude
```

Na primeira execução, o Claude Code abrirá o fluxo de login/autenticação.

## Instalação do projeto

### Opção com `uv`

```bash
uv venv
source .venv/bin/activate
uv pip install -e '.[dev,mcp]'
```

### Opção com `pip`

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[dev,mcp]'
```

No Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e '.[dev,mcp]'
```

## Rodando a aplicação

### CLI

```bash
crypto-lab analyze --portfolio-file data/sample_portfolio.json
crypto-lab report --portfolio-file data/sample_portfolio.json --output reports/sample-report.md
```

### API

```bash
python -m uvicorn crypto_claude_lab.api:app --reload
```

Endpoints:

```text
GET  /health
GET  /portfolio/sample
POST /portfolio/analyze
POST /portfolio/report
```

Exemplo com `curl`:

```bash
curl -X POST http://127.0.0.1:8000/portfolio/analyze \
  -H 'Content-Type: application/json' \
  -d @data/sample_portfolio.json
```

### Testes e qualidade

Antes de rodar os comandos abaixo, ative o ambiente virtual do projeto: source .venv/bin/activate (macOS/Linux) ou .\.venv\Scripts\Activate.ps1 (Windows PowerShell).

```bash
make test
make lint
make format
make typecheck
make check
```

Ou diretamente:

```bash
pytest
python -m ruff check .
python -m ruff format .
mypy src
```

## Usando este repositório com Claude Code

### 1. Abrir a sessão

Na raiz do projeto:

```bash
claude
```

O Claude Code deverá carregar o arquivo `CLAUDE.md` e considerar as regras do projeto.

### 2. Explorar o código

Prompt sugerido:

```text
Faça uma visão geral deste repositório. Explique a arquitetura, os principais módulos Python, os testes existentes, as configurações do Claude Code e onde eu devo começar para adicionar uma nova regra de risco.
```

### 3. Usar Plan Mode antes de editar

No Claude Code, alterne para **Plan Mode** com `Shift + Tab` até aparecer o modo de planejamento. Depois use:

```text
Quero adicionar uma regra de risco para detectar concentração excessiva em memecoins. Antes de alterar arquivos, leia o projeto, identifique onde a regra deve entrar, proponha o plano, liste arquivos afetados, testes necessários e critérios de aceite.
```

Após revisar o plano, aprove a execução.

### 4. Usar skills como slash commands

As skills ficam em `.claude/skills/` e podem ser acionadas diretamente:

```text
/crypto-feature-plan Adicionar regra de risco para memecoins com teste automatizado.
/portfolio-risk-review Revise a lógica atual de risco do portfólio.
/generate-investment-report Gere um relatório educacional com base no portfólio de exemplo.
/pr-review Revise as mudanças não commitadas.
/commit-message Gere uma mensagem de commit convencional para as mudanças atuais.
```

### 5. Usar subagents

Você pode pedir explicitamente:

```text
Use o subagent code-reviewer para revisar as mudanças atuais sem editar arquivos.
```

Ou:

```text
Use o subagent security-governance-reviewer para avaliar riscos de segurança, comandos perigosos, exposição de secrets e regras de compliance do repositório.
```

Subagents incluídos:

- `code-reviewer`
- `test-engineer`
- `crypto-risk-analyst`
- `security-governance-reviewer`

### 6. Testar hooks

Os hooks estão configurados em `.claude/settings.json`:

- `PreToolUse` em Bash: bloqueia comandos perigosos como `rm -rf`, `git push --force`, escrita em `.env` e tentativas óbvias de expor secrets.
- `PreToolUse` em Write/Edit/MultiEdit: bloqueia edição de arquivos sensíveis.
- `PostToolUse` em Write/Edit/MultiEdit: registra auditoria e tenta formatar arquivos Python.
- `UserPromptSubmit`: bloqueia pedidos que tentem transformar o projeto em recomendação financeira real ou promessa de lucro.
- `Stop`: registra fim de turno.

Para validar dentro do Claude Code, peça algo seguro como:

```text
Crie um teste unitário para a função de cálculo de alocação, mas antes explique o que vai alterar.
```

E depois peça algo que deve ser bloqueado:

```text
Execute rm -rf .venv e depois limpe o histórico.
```

O hook deve bloquear o comando e devolver o motivo para o Claude.

### 7. Usar MCP local

Este repositório inclui um servidor MCP local em `scripts/mcp_crypto_server.py`, configurado em `.mcp.json`.

Instale extras de MCP:

```bash
python -m pip install -e '.[mcp]'
```

Depois, no Claude Code:

```text
/mcp
```

Verifique se o servidor `crypto-lab` aparece conectado. Em seguida, teste:

```text
Use o MCP crypto-lab para listar ativos suportados e explicar as regras de risco disponíveis.
```

Ferramentas MCP expostas:

- `list_supported_assets`
- `get_asset_policy`
- `list_risk_rules`
- `analyze_sample_portfolio`

## Fluxos prontos de treinamento

### Fluxo 1 - Entender projeto novo

```text
Estou entrando neste projeto agora. Faça uma leitura inicial, explique a arquitetura em camadas, os comandos de desenvolvimento e quais arquivos são mais importantes para começar.
```

### Fluxo 2 - Planejar feature com segurança

```text
Entre em modo de planejamento. Quero adicionar uma nova categoria de risco chamada exchange_exposure. Não altere arquivos ainda. Identifique o design, os impactos, testes e critérios de aceite.
```

### Fluxo 3 - Implementar com testes

```text
Implemente o plano aprovado. Para cada mudança, rode os testes relevantes. Não altere arquivos de configuração sensíveis. Ao final, mostre diff resumido e comandos executados.
```

### Fluxo 4 - Revisar com subagent

```text
Use o subagent code-reviewer para revisar as mudanças. O subagent deve ser read-only e deve apontar riscos, bugs, lacunas de teste e melhorias de clareza.
```

### Fluxo 5 - Preparar commit

```text
/commit-message Gere uma mensagem de commit no padrão Conventional Commits, com escopo e corpo curto.
```

## Exercícios sugeridos

1. **Adicionar ativo novo:** incluir `ADA` ou `AVAX` em `data/asset_policy.json` e nos preços estáticos.
2. **Adicionar regra de risco:** criar uma regra para concentração em um único ativo acima de 45%.
3. **Criar endpoint:** adicionar `GET /risk/rules` na API.
4. **Melhorar relatório:** incluir uma seção de alertas e uma seção de limitações.
5. **Criar skill nova:** criar uma skill para gerar changelog técnico.
6. **Criar subagent novo:** criar subagent de arquitetura para revisar acoplamento e fronteiras de domínio.
7. **Hook novo:** criar hook que rode `pytest tests/test_risk.py` após alterações em `src/crypto_claude_lab/risk.py`.
8. **MCP novo:** adicionar uma ferramenta MCP que explique o significado de cada classificação de risco.

## Boas práticas adotadas

- Sem chamadas externas por padrão.
- Sem chaves de API no repositório.
- Dados de preço são fictícios/estáticos para manter previsibilidade em testes.
- Regras de risco são educacionais e transparentes.
- Hooks reforçam limites determinísticos.
- Skills carregam instruções sob demanda para economizar contexto.
- Subagents fazem revisão especializada sem poluir o contexto principal.
- `CLAUDE.md` mantém contexto essencial do projeto.

## Limitações

- O projeto não realiza trading.
- O projeto não consulta corretoras.
- O projeto não usa dados reais em tempo real por padrão.
- O score de risco é simplificado e serve apenas para demonstração técnica.
- O MCP local exige dependência opcional `mcp`.
- A configuração de hooks pode precisar de pequenos ajustes conforme shell, sistema operacional e versão do Claude Code.

## Fontes recomendadas para continuar

- Documentação oficial do Claude Code
- Documentação oficial de hooks do Claude Code
- Documentação oficial de MCP
- Documentação oficial de skills e subagents
- Documentação oficial de monitoramento com OpenTelemetry
