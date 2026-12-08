from sys import stdin
import heapq

amount_vertexes, start_ver, end_ver = map(int, stdin.readline().split())

graph = {i : dict() for i in range(1, amount_vertexes + 1)}

for cur_i in range(1, amount_vertexes + 1):
    i_adjacency = list(map(int, stdin.readline().split()))

    for close_i in range(amount_vertexes):
        if(i_adjacency[close_i] >= 0):
            graph[cur_i][close_i + 1] = i_adjacency[close_i]

dist_vers = {ver : float("inf") for ver in graph}
dist_vers[start_ver] = 0
prev_ver = {ver : -1 for ver in graph}
heap_next_path = []
heapq.heappush(heap_next_path, (0, start_ver))

while(heap_next_path):
    cur_dist, cur_ver = heapq.heappop(heap_next_path)

    if(cur_ver == end_ver):
        break

    if(cur_dist > dist_vers[cur_ver]):
        continue

    for close_ver, close_dist in graph[cur_ver].items():
        new_dist = cur_dist + close_dist

        if(new_dist < dist_vers[close_ver]):
            dist_vers[close_ver] = new_dist
            prev_ver[close_ver] = cur_ver
            heapq.heappush(heap_next_path, (new_dist, close_ver))

if(dist_vers[end_ver] == float("inf")):
    print(-1)
else:
    cur_ver = end_ver
    res_path = [cur_ver]

    while(prev_ver[cur_ver] != -1):
        cur_ver = prev_ver[cur_ver]
        res_path.append(cur_ver)

    print(*res_path[::-1])