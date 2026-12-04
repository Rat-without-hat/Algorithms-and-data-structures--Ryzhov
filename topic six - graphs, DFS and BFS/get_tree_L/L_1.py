from sys import stdin
from collections import deque

amount_vertexes, amount_edges = map(int, stdin.readline().split())

adjacent_list = {ind_ver : [] for ind_ver in range(1, amount_vertexes + 1)}

for _ in range(amount_edges):
    ver_1, ver_2 = map(int, stdin.readline().split())
    adjacent_list[ver_1].append(ver_2)
    adjacent_list[ver_2].append(ver_1)

next_vers = deque()
list_visited = [False for _ in range(amount_vertexes)]
res_tree = []

next_vers.append(1)

while(next_vers):
    cur_ver = next_vers.popleft()

    list_visited[cur_ver - 1] = True

    for close_ver in adjacent_list[cur_ver]:
        if(not(list_visited[close_ver - 1])):
            res_tree.append(f"{cur_ver} {close_ver}")
            list_visited[close_ver - 1] = True
            next_vers.append(close_ver)

print("\n".join(res_tree))