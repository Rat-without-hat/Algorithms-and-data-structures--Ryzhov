import heapq
from sys import stdin 

amount_nodes, start_node, end_node = map(int, stdin.readline().split())

graph = {i : dict() for i in range(1, amount_nodes + 1)}

for i in range(1, amount_nodes + 1):
    i_adjacency = list(map(int, stdin.readline().split()))

    for close_node in range(1, amount_nodes + 1):
        if(i_adjacency[close_node - 1] >= 0):
            graph[i][close_node] = i_adjacency[close_node - 1]

heap_next_path = []
dist = {node : float("inf") for node in graph}
dist[start_node] = 0
heapq.heappush(heap_next_path, (0, start_node))

while(heap_next_path):
    cur_dist, cur_node = heapq.heappop(heap_next_path)

    if(cur_node == end_node):
        break

    if(cur_dist > dist[cur_node]):
        continue

    for close_node, close_dist in graph[cur_node].items():
        new_dist = cur_dist + close_dist

        if(new_dist < dist[close_node]):
            dist[close_node] = new_dist
            heapq.heappush(heap_next_path, (new_dist, close_node))

if(dist[end_node] == float("inf")):
    print(-1)
else:
    print(dist[end_node])