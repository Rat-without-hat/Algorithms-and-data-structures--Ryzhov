from sys import stdin

amount_vertexes, amount_edges = map(int, stdin.readline().split())

list_visited = [False for _ in range(amount_vertexes)]
res_tree = []

for _ in range(amount_edges):
    ver_1, ver_2 = map(int, stdin.readline().split())
    if(not(list_visited[ver_1 - 1] and list_visited[ver_2 - 1])):
        list_visited[ver_1 - 1] = True
        list_visited[ver_2 - 1] = True
        res_tree.append(f"{ver_1} {ver_2}")

print("\n".join(res_tree))