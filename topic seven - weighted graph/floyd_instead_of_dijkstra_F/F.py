from sys import stdin

amount_vers, start_ver, end_ver = map(int, stdin.readline().split())
start_ver -= 1
end_ver -= 1

graph = [list(map(int, stdin.readline().split())) for _ in range(amount_vers)]

for inter_ver in range(amount_vers):
    for ver_from in range(amount_vers):
        for ver_to in range(amount_vers):
            if((graph[ver_from][inter_ver] != -1) and (graph[inter_ver][ver_to] != -1)):
                if(graph[ver_from][ver_to] == -1):
                    graph[ver_from][ver_to] = graph[ver_from][inter_ver] + graph[inter_ver][ver_to]
                else:
                    if(graph[ver_from][ver_to] > (graph[ver_from][inter_ver] + graph[inter_ver][ver_to])):
                        graph[ver_from][ver_to] = graph[ver_from][inter_ver] + graph[inter_ver][ver_to]

print(graph[start_ver][end_ver])