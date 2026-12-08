from sys import stdin

amount_vers, start_ver, end_ver = map(int, stdin.readline().split())
start_ver -= 1
end_ver -= 1

graph = [list(map(int, stdin.readline().split())) for _ in range(amount_vers)]

visited_vers = [False] * amount_vers
dist_vers = [float("inf")] * amount_vers
dist_vers[start_ver] = 0

for _ in range(amount_vers):
    ind_min = -1
    min_dist = float("inf")

    for i in range(amount_vers):
        if((dist_vers[i] < min_dist) and (not(visited_vers[i]))):
            ind_min = i
            min_dist = dist_vers[i]

    if((ind_min == -1) or (ind_min == end_ver)):
        break

    visited_vers[ind_min] = True

    for close_ver in range(amount_vers):
        if((graph[ind_min][close_ver] >= 0) and (not(visited_vers[close_ver]))):
            if((min_dist + graph[ind_min][close_ver]) < dist_vers[close_ver]):
                dist_vers[close_ver] = min_dist + graph[ind_min][close_ver]

if(dist_vers[end_ver] == float("inf")):
    print(-1)
else:
    print(dist_vers[end_ver])