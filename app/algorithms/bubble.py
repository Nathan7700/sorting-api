def bubble_sort(numbers):
    """Retorna (lista_ordenada, {"comparisons": n})."""
    arr = list(numbers)
    comparisons = 0
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if arr[j] < arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr, {"comparisons": comparisons}
