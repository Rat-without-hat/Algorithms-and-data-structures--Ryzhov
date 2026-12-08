from sys import stdin
import heapq

INF = 2_009_000_999

def dijkstra(source_graph, start_ver):

    amount_vertexes = len(source_graph)

    dist_vers = [INF] * amount_vertexes
    dist_vers[start_ver] = 0
    heap_next_path = []
    heapq.heappush(heap_next_path, (0, start_ver))

    while(heap_next_path):
        cur_dist, cur_ver = heapq.heappop(heap_next_path)

        if(cur_dist > dist_vers[cur_ver]):
            continue

        for close_ver, close_dist in source_graph[cur_ver].items():
            new_dist = cur_dist + close_dist

            if(new_dist < dist_vers[close_ver]):
                dist_vers[close_ver] = new_dist
                heapq.heappush(heap_next_path, (new_dist, close_ver))

    return dist_vers

amount_graphs = int(stdin.readline())

for _ in range(amount_graphs):
    amount_vers, amount_edges = map(int, stdin.readline().split())

    graph = {i : dict() for i in range(amount_vers)}

    for _ in range(amount_edges):
        ind_from, ind_to, dist = map(int, stdin.readline().split())
        graph[ind_from][ind_to] = dist
        graph[ind_to][ind_from] = dist

    start_ver = int(stdin.readline())

    print(*dijkstra(graph, start_ver))