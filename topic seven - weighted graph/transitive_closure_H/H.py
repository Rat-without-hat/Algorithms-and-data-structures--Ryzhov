from sys import stdin

amount_vers = int(stdin.readline())

graph = [list(map(int, stdin.readline().split())) for _ in range(amount_vers)]

for inter_ver in range(amount_vers):
    for ver_from in range(amount_vers):
        for ver_to in range(amount_vers):
            if((graph[ver_from][inter_ver] == 1) and (graph[inter_ver][ver_to] == 1)):
                graph[ver_from][ver_to] = 1

for i in range(amount_vers):
    print(*graph[i])