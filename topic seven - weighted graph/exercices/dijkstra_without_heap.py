from sys import stdin

def dijkstra(source_graph, start_node, end_node):
    amount_nodes = len(source_graph)
    list_visited = [False] * amount_nodes
    list_dist = [float("inf")] * amount_nodes
    list_dist[start_node] = 0

    for _ in range(amount_nodes):
        min_dist = float("inf")
        ind_min = -1

        for i in range(amount_nodes):
            if((not(list_visited[i])) and (min_dist > list_dist[i])):
                min_dist = list_dist[i]
                ind_min = i

        if(ind_min == -1):
            break

        list_visited[ind_min] = True

        for i in range(amount_nodes):
            if(source_graph[ind_min][i] >= 0):
                list_dist[i] = min(list_dist[ind_min] + source_graph[ind_min][i], list_dist[i])

    return list_dist[end_node] if list_dist[end_node] != float("inf") else -1

amount_nodes, start_node, end_node = map(int, stdin.readline().split())

start_node -= 1
end_node -= 1

work_graph = [[] for _ in range(amount_nodes)]

for i in range(amount_nodes):
    work_graph[i] = list(map(int, stdin.readline().split()))

print(dijkstra(work_graph, start_node, end_node))