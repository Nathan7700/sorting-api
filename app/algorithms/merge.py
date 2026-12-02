import time


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def merge_sort(numbers):
    """Retorna (lista_ordenada, {"execution_time_ms": ms})."""
    start = time.perf_counter()

    def _sort(arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        return _merge(_sort(arr[:mid]), _sort(arr[mid:]))

    result = _sort(list(numbers))
    elapsed_ms = (time.perf_counter() - start) * 1000
    return result, {"execution_time_ms": round(elapsed_ms, 3)}
