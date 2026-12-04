from sys import stdin

def dfs_time(source_graph, time_in, time_out, visited_list, cur_ver):
    global cur_time
    cur_time += 1
    list_time_in[cur_ver - 1] = cur_time

    for next_ver in source_graph[cur_ver]:
        if(not(visited_list[next_ver - 1])):
            visited_list[next_ver - 1] = True
            dfs_time(source_graph, time_in, time_out, visited_list, next_ver)

    cur_time += 1
    list_time_out[cur_ver - 1] = cur_time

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

cur_time = 0

dfs_time(adjacency_list, list_time_in, list_time_out, list_visited, root_ver)

amount_ops = int(stdin.readline())

for _ in range(amount_ops):
    ancestor_ver, ver = map(int, stdin.readline().split())

    print(int((list_time_in[ancestor_ver - 1] < list_time_in[ver - 1]) and ((list_time_out[ver - 1] < list_time_out[ancestor_ver - 1]))))