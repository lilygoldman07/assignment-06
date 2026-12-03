from collections import deque
from heapq import heappush, heappop 

def shortest_shortest_path(graph, source):
    """
    Params: 
      graph.....a graph represented as a dict where each key is a vertex
                and the value is a set of (vertex, weight) tuples (as in the test case)
      source....the source node
      
    Returns:
      a dict where each key is a vertex and the value is a tuple of
      (shortest path weight, shortest path number of edges). See test case for example.
    """
    ### TODO
    result = {}
    frontier = []
    heappush(frontier, (0, 0, source))
    while len(frontier) != 0:
        weight, num_edges, node = heappop(frontier)
        if node in result:
            continue  # already found its shortest shortest path
        result[node] = (weight, num_edges)
        for neighbor, w in graph[node]:
            if neighbor not in result:
                heappush(frontier, (weight + w, num_edges + 1, neighbor))
    return result

def bfs_path(graph, source):
    """
    Returns:
      a dict where each key is a vertex and the value is the parent of 
      that vertex in the shortest path tree.
    """
    ###TODO
    parents = {}
    visited = set([source])
    frontier = deque([source])
    while len(frontier) != 0:
        node = frontier.popleft()
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                parents[neighbor] = node  # record who discovered it
                frontier.append(neighbor)
    return parents
    
def get_path(parents, destination):
    """
    Returns:
      The shortest path from the source node to this destination node 
      (excluding the destination node itself). See test_get_path for an example.
    """
    ###TODO
    path = ""
    node = destination
    # follow parent links back until we reach the source (which has no parent)
    while node in parents:
        node = parents[node]
        path = node + path
    return path
