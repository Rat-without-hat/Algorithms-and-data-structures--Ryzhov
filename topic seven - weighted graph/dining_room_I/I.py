from sys import stdin

amount_builds, amount_roads = map(int, stdin.readline().split())

graph = [[float("inf") if i != j else 0 for j in range(amount_builds)]  for i in range(amount_builds)]

for _ in range(amount_roads):
    build_from, build_to, dist = map(int, stdin.readline().split())
    if((graph[build_from - 1][build_to - 1] == -1) or (graph[build_from - 1][build_to - 1] > dist)):
        graph[build_from - 1][build_to - 1] = dist
        graph[build_to - 1][build_from - 1] = dist

for inter_build in range(amount_builds):
    for build_from in range(amount_builds):
        for build_to in range(amount_builds):
            if((graph[build_from][inter_build] != -1) and (graph[inter_build][build_to] != -1)):
                if(graph[build_from][build_to] == -1):
                    graph[build_from][build_to] = graph[build_from][inter_build] + graph[inter_build][build_to]
                elif(graph[build_from][build_to] > (graph[build_from][inter_build] + graph[inter_build][build_to])):
                    graph[build_from][build_to] = graph[build_from][inter_build] + graph[inter_build][build_to]

list_max_dist = [(max(graph[i]), i + 1) for i in range(amount_builds)]

print(min(list_max_dist)[1])