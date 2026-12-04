from sys import stdin
from collections import deque

amount_vertexes = int(stdin.readline())

adjacency_list = {ind_ver : [] for ind_ver in range(1, amount_vertexes + 1)}

list_parents = list(map(int, stdin.readline().split()))
list_visited = [False for _ in range(amount_vertexes)]

for ver in range(1, len(list_parents) + 1):
    if(list_parents[ver - 1] != 0):
        adjacency_list[list_parents[ver - 1]].append(ver)
    else:
        root_ver = ver

list_time_in = [-1 for _ in range(amount_vertexes)]
list_time_out = [-1 for _ in range(amount_vertexes)]

next_ver = []
cur_time = 0

next_ver.append((root_ver, 0))

while(next_ver):

    cur_ver, cur_status = next_ver.pop()
    cur_time += 1

    if(cur_status == 0):
        list_time_in[cur_ver - 1] = cur_time

        next_ver.append((cur_ver, 1))

        for close_ver in adjacency_list[cur_ver]:
            next_ver.append((close_ver, 0))
    else:
        list_time_out[cur_ver - 1] = cur_time

amount_ops = int(stdin.readline())

for _ in range(amount_ops):
    ancestor_ver, ver = map(int, stdin.readline().split())

    print(int((list_time_in[ancestor_ver - 1] < list_time_in[ver - 1]) and ((list_time_out[ver - 1] < list_time_out[ancestor_ver - 1]))))