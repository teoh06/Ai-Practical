def depth_limited_search(graph, start, goal, limit, path=[]):
    path = path + [start]
    
    if start == goal:
        return path 
    
    if limit == 0:
        return None
    
    for node in graph[start]:
        if node not in path:
            result = depth_limited_search(graph, node, goal, limit - 1 , path)
            if result is not None:
                return result 
            
    return None

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

print(depth_limited_search(graph, 'D', 'F', 3))