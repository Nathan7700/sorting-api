import random
import time


def quick_sort(numbers):
    """Retorna (lista_ordenada, {"execution_time_ms": ms})."""
    start = time.perf_counter()

    def _quick(arr):
        if len(arr) <= 1:
            return arr
        # Pivô aleatório evita o pior caso (O(n²)) em listas já ordenadas.
        pivot = random.choice(arr)
        less = [x for x in arr if x < pivot]
        equal = [x for x in arr if x == pivot]
        greater = [x for x in arr if x > pivot]
        return _quick(less) + equal + _quick(greater)

    result = _quick(list(numbers))
    elapsed_ms = (time.perf_counter() - start) * 1000
    return result, {"execution_time_ms": round(elapsed_ms, 3)}
