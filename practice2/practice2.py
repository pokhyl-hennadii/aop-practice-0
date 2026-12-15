def bubble_sort(arr):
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


def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def bfs(graph, start):
    visited = {start}
    queue = [start]
    order = []
    while queue:
        vertex = queue.pop(0)
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def task1():
    numbers = [34, 10, 98, 20, 76]
    sorted_numbers = bubble_sort(numbers)
    print(f"Завдання 1: {sorted_numbers}")
    return sorted_numbers


def task2(sorted_numbers):
    index_76 = binary_search(sorted_numbers, 76)
    index_50 = binary_search(sorted_numbers, 50)
    print(f"Завдання 2: індекс 76 => {index_76}; індекс 50 => {index_50}")


def task3():
    graph = {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F'], 'D': [], 'E': ['F'], 'F': []}
    print(f"Завдання 3: {bfs(graph, 'A')}")


def main():
    result = task1()
    task2(result)
    task3()


if __name__ == '__main__':
    main()