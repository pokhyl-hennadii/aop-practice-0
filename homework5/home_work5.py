def dijkstra(graph, start):
    distances = {vertex: float('inf') for vertex in graph}
    distances[start] = 0
    visited = set()

    while len(visited) < len(graph):
        current = None
        for vertex in graph:
            if vertex not in visited:
                if current is None or distances[vertex] < distances[current]:
                    current = vertex

        if distances[current] == float('inf'):
            break

        visited.add(current)

        for neighbor, weight in graph[current].items():
            new_distance = distances[current] + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

    return distances


if __name__ == '__main__':
    graph_weighted = {
        'A': {'B': 3, 'C': 6, 'D': 1},
        'B': {'A': 3, 'E': 8},
        'C': {'A': 6, 'D': 4, 'E': 4},
        'D': {'A': 1, 'C': 4, 'E': 12},
        'E': {'B': 8, 'C': 4, 'D': 12}
    }
    start = 'A'
    print(f"Найкоротші відстані: {dijkstra(graph_weighted, start)}")