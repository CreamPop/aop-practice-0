def bubble_sort(arr: list[int]) -> list[int]:
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def binary_search(arr: list[int], target: int) -> int:
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bfs(graph: dict[str, list[str]], start: str) -> list[str]:
    visited = {start}
    queue = [start]
    order = []

    while queue:
        node = queue.pop(0)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return order


if __name__ == "__main__":
    numbers = [34, 10, 98, 20, 76]
    sorted_numbers = bubble_sort(numbers)
    print(sorted_numbers)

    idx_76 = binary_search(sorted_numbers, 76)
    idx_50 = binary_search(sorted_numbers, 50)
    print(f"індекс 76 => {idx_76}; індекс 50 => {idx_50}")

    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }
    traversal_order = bfs(graph, "A")
    print(traversal_order)
