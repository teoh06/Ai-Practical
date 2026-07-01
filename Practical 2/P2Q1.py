def find_all_paths(graph, start, end, path=[]):
    path = path + [start]

    if start == end:
        return [path]

    if start not in graph:
        return []

    paths = []

    for node in graph[start]:
        if node not in path:
            newpaths = find_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)

    return paths


def find_shortest_path(graph, start, end):
    all_paths = find_all_paths(graph, start, end)

    if not all_paths:
        return None

    shortest = all_paths[0]

    for path in all_paths:
        if len(path) < len(shortest):
            shortest = path

    return shortest


graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

print(find_shortest_path(graph, 'D', 'F'))