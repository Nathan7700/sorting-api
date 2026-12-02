from .bubble import bubble_sort
from .merge import merge_sort
from .quick import quick_sort
from .selection import selection_sort

# Registro central: nome -> função (lista) -> (lista_ordenada, métricas)
ALGORITHMS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
    "quick": quick_sort,
    "merge": merge_sort,
}
