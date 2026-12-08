from sys import stdin

amount_vers = int(stdin.readline())

graph = [list(map(int, stdin.readline().split())) for _ in range(amount_vers)]

for inter_ver in range(amount_vers):
    for ver_from in range(amount_vers):
        for ver_to in range(amount_vers):
            if(graph[ver_from][ver_to] > (graph[ver_from][inter_ver] + graph[inter_ver][ver_to])):
                graph[ver_from][ver_to] = graph[ver_from][inter_ver] + graph[inter_ver][ver_to]

flag_pos = True
pos_min = float("inf")

for ver_from in range(amount_vers):
    for ver_to in range(amount_vers):
        if(ver_from != ver_to):
            if(pos_min > graph[ver_from][ver_to]):
                pos_min = graph[ver_from][ver_to]
        else:
            if(graph[ver_from][ver_to] < 0):
                flag_pos = False
                break
    else:
        continue
    break

if(flag_pos):
    print(pos_min)
else:
    print(-1)