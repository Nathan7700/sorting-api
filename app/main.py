import logging
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, StrictFloat, StrictInt

from app import config
from app.algorithms import ALGORITHMS
from app.logging_config import log_event, setup_logging

setup_logging()

app = FastAPI(title="API de Algoritmos de Ordenação")


class SortRequest(BaseModel):
    algorithm: str
    numbers: list[StrictInt | StrictFloat]


def error_response(message, details=None):
    body = {"error": message}
    if details:
        body["details"] = details
    return JSONResponse(status_code=400, content=body)


@app.exception_handler(RequestValidationError)
async def validation_handler(request, exc):
    details = [
        f"{'.'.join(str(p) for p in e['loc'][1:]) or 'body'}: {e['msg']}"
        for e in exc.errors()
    ]
    return error_response(
        "Requisição inválida. Envie JSON no formato "
        '{"algorithm": "bubble", "numbers": [3, 1, 2]} com números válidos.',
        details,
    )


STATIC_DIR = Path(__file__).parent / "static"


@app.get("/", include_in_schema=False)
def interface():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/version")
def version():
    # Vem do IMAGE_TAG do docker-compose: mostra qual imagem está rodando (útil no rollback)
    return {"version": os.getenv("APP_VERSION", "desconhecida")}


@app.get("/health")
def health():
    log_event(logging.INFO, "requisição", route="/health")
    return {"status": "ok"}


@app.get("/algorithms")
def list_algorithms():
    log_event(logging.INFO, "requisição", route="/algorithms")
    return {"algorithms": list(ALGORITHMS)}


@app.post("/sort")
def sort(req: SortRequest):
    name = req.algorithm.strip().lower()
    if name not in ALGORITHMS:
        log_event(
            logging.WARNING, "algoritmo inexistente",
            route="/sort", algorithm=req.algorithm,
        )
        return error_response(
            f"Algoritmo '{req.algorithm}' não existe.",
            [f"Disponíveis: {', '.join(sorted(ALGORITHMS))}"],
        )
    if len(req.numbers) == 0:
        return error_response("A lista 'numbers' não pode ser vazia.")
    if len(req.numbers) > config.MAX_LIST_SIZE:
        return error_response(
            f"Lista muito grande. Máximo permitido: {config.MAX_LIST_SIZE} itens."
        )

    log_event(
        logging.INFO, "requisição",
        route="/sort", algorithm=name, input_size=len(req.numbers),
    )
    if len(req.numbers) > config.WARN_LIST_SIZE:
        log_event(
            logging.WARNING,
            f"lista grande: {len(req.numbers)} itens (> {config.WARN_LIST_SIZE})",
            route="/sort", algorithm=name, input_size=len(req.numbers),
        )

    sorted_list, metrics = ALGORITHMS[name](req.numbers)
    return {
        "algorithm": name,
        "input_size": len(req.numbers),
        "sorted": sorted_list,
        **metrics,
    }
