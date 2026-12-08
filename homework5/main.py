#Самостійна робота №5
#Дисципліна:** Алгоритмізація та основи програмування
#Виконав:** студент групи Б2F501ЗОН26 213з Honcharenko Oleh

def dijkstra(graph, start):
    distances = {vertex: float("inf") for vertex in graph}
    distances[start] = 0
    visited = set()

    while len(visited) < len(graph):
        current_vertex = None
        current_min_distance = float("inf")

        for vertex, distance in distances.items():
            if vertex not in visited and distance < current_min_distance:
                current_min_distance = distance
                current_vertex = vertex

        if current_vertex is None or current_min_distance == float("inf"):
            break

        visited.add(current_vertex)

        for neighbor, weight in graph[current_vertex].items():
            if neighbor not in visited:
                new_distance = current_min_distance + weight
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance

    return distances


graph_weighted = {
    "A": {"B": 3, "C": 6, "D": 1},
    "B": {"A": 3, "E": 8},
    "C": {"A": 6, "D": 4, "E": 4},
    "D": {"A": 1, "C": 4, "E": 12},
    "E": {"B": 8, "C": 4, "D": 12},
}
start = "A"

result = dijkstra(graph_weighted, start)
print(result)
