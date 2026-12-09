# API de Algoritmos de Ordenação

API REST em Python (FastAPI) que ordena listas de números usando quatro
algoritmos clássicos e devolve métricas da execução.
Projeto da disciplina de Integração DevOps — Nathan e João Wíctor.

## Algoritmos

| Algoritmo | Nome na API | Métrica retornada |
|-----------|-------------|-------------------|
| Bubble Sort | `bubble` | `comparisons` |
| Selection Sort | `selection` | `comparisons` |
| Quick Sort | `quick` | `execution_time_ms` |
| Merge Sort | `merge` | `execution_time_ms` |

## Endpoints

### `POST /sort`
Corpo:
```json
{"algorithm": "bubble", "numbers": [5, 2, 9, 1]}
```
Resposta `200`:
```json
{"algorithm": "bubble", "input_size": 4, "sorted": [1, 2, 5, 9], "comparisons": 6}
```
Retorna `400 Bad Request` com `{"error": "...", "details": [...]}` para:
algoritmo inexistente, lista vazia, lista maior que `MAX_LIST_SIZE`,
JSON malformado ou valores que não são números.

### `GET /health`
Status da API.

### `GET /algorithms`
Lista os algoritmos disponíveis.

### `GET /version`
Versão (tag da imagem) em execução.

### `GET /`
Interface web para ordenar, comparar e visualizar os algoritmos.

## Configuração

Copie `.env.example` para `.env`:

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `APP_HOST` | `0.0.0.0` | Host do servidor |
| `APP_PORT` | `8000` | Porta |
| `MAX_LIST_SIZE` | `10000` | Tamanho máximo da lista aceita em `POST /sort` |
| `WARN_LIST_SIZE` | `1000` | Listas maiores que isso geram alerta (WARNING) no log |
| `LOG_LEVEL` | `INFO` | Nível de log |

## Como rodar localmente

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Documentação interativa em `http://localhost:8000/docs`.

## Testes

```bash
python -m pytest -v
```
Os testes cobrem a ordenação dos 4 algoritmos, a rejeição de algoritmo
inexistente (400), o `GET /health` e a interface web.
Eles rodam automaticamente no GitHub Actions a cada push e Pull Request.

## Estratégia Git (GitHub Flow)

- A branch `main` está sempre estável; ninguém faz push direto nela.
- Todo trabalho entra por branch (`feat/...`, `fix/...`, `docs/...`, `ci/...`).
- Cada mudança vira um Pull Request revisado e aprovado pelo outro integrante.
- O merge só acontece com o pipeline verde.
- Commits curtos e descritivos (ex.: `feat: adiciona bubble sort`).

| PR | Branch | Autor | Conteúdo |
|----|--------|-------|----------|
| #1 | `feat/api-core-bubble` | Nathan | Base da API, `/sort`, Bubble e Selection |
| #2 | `feat/health-quickmerge` | João Wíctor | Quick/Merge, `/health`, `/algorithms`, logs |
| #3 | `feat/unit-tests` | Nathan | Testes automatizados |
| #4 | `feat/docker-compose` | João Wíctor | Dockerfile e docker-compose |
| #5 | `ci/github-actions` | Ambos | Pipeline CI/CD |
| #6 | `opentelemetry-api` | João | correção |
| #7 | `fix/teste-falha-ci` | Nathan | Falha controlada e correção |
| #8 | `feat/interface-web` | João Wíctor | Interface web e `/version` |

## CI/CD

O pipeline (`.github/workflows/ci.yml`) roda no GitHub Actions em Pull Requests
e pushes para a `main`.

| Job | O que faz | Quando roda |
|-----|-----------|-------------|
| `test` | Executa os testes com `pytest` | PR e push |
| `security` | Audita as dependências com `pip-audit` | PR e push |
| `docker` | Constrói a imagem e publica no GHCR | Só no push para a `main` |

O job `docker` depende de `test` e `security`: se um deles falhar, nenhuma imagem
é publicada. Cada imagem recebe duas tags: `latest` e o SHA do commit.

## Docker

A imagem usa `python:3.12-slim`, roda com usuário sem privilégios de root e tem
`HEALTHCHECK` em `GET /health`.

Construir e rodar a partir do código local:
```bash
docker compose up -d --build
```

Rodar a imagem publicada no GHCR:
```bash
docker compose pull
docker compose up -d --no-build
docker compose ps
```

A API fica em `http://localhost:8000/`. Para encerrar: `docker compose down`.

## Rollback

Como cada imagem fica publicada com o SHA do commit, voltar de versão é trocar a
tag em `IMAGE_TAG`, sem alterar o código nem reconstruir a imagem.

PowerShell:
```powershell
$env:IMAGE_TAG="a2d9df0830ad09bf904a7b4da2b1716889189119"
docker compose pull
docker compose up -d --no-build
docker inspect (docker compose ps -q api) --format "{{.Config.Image}}"
```

Linux/macOS:
```bash
export IMAGE_TAG=a2d9df0830ad09bf904a7b4da2b1716889189119
docker compose pull
docker compose up -d --no-build
docker inspect $(docker compose ps -q api) --format "{{.Config.Image}}"
```

No exemplo, a versão restaurada é a anterior à interface web: `/` e `/version`
retornam 404, enquanto `/health` e `POST /sort` continuam funcionando. Para
voltar à `latest`, remova a variável (`Remove-Item Env:IMAGE_TAG` ou
`unset IMAGE_TAG`) e repita o `pull` e o `up`.
