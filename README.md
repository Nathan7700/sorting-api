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

## Configuração

Copie `.env.example` para `.env`:

| Variável | Padrão | Descrição |
|----------|--------|-----------|
| `APP_HOST` | `0.0.0.0` | Host do servidor |
| `APP_PORT` | `8000` | Porta |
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
São 6 testes automatizados: ordenação correta de cada um dos 4 algoritmos,
rejeição de algoritmo inexistente (400) e `GET /health` retornando 200.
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

<!-- João Wíctor: acrescente abaixo as seções CI/CD, Docker e Rollback. -->
