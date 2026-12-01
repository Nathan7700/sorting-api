def selection_sort(numbers):
    """Retorna (lista_ordenada, {"comparisons": n})."""
    arr = list(numbers)
    comparisons = 0
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr, {"comparisons": comparisons}
