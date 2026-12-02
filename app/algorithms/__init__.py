from .bubble import bubble_sort
from .selection import selection_sort

# Registro central: nome -> função (lista) -> (lista_ordenada, métricas)
# João Wíctor adiciona "quick" e "merge" aqui (PR #2).
ALGORITHMS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
}
