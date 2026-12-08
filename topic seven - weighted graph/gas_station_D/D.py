from sys import stdin
import heapq

amount_cities = int(stdin.readline())
city_gas_prices = list(map(int, stdin.readline().split()))

start_city = 1
end_city = amount_cities

amount_roads = int(stdin.readline())
graph_cities = {i : dict() for i in range(1, amount_cities + 1)}

for _ in range(amount_roads):
    ind_from, ind_to = map(int, stdin.readline().split())
    graph_cities[ind_from][ind_to] = city_gas_prices[ind_from - 1]
    graph_cities[ind_to][ind_from] = city_gas_prices[ind_to - 1]

dist_cities = {city : float("inf") for city in graph_cities}
dist_cities[start_city] = 0
heap_next_path = []
heapq.heappush(heap_next_path, (0, start_city))

while(heap_next_path):
    cur_dist, cur_city = heapq.heappop(heap_next_path)

    if(cur_city == end_city):
        break

    if(cur_dist > dist_cities[cur_city]):
        continue

    for close_city, close_dist in graph_cities[cur_city].items():
        new_dist = cur_dist + close_dist

        if(new_dist < dist_cities[close_city]):
            dist_cities[close_city] = new_dist
            heapq.heappush(heap_next_path, (new_dist, close_city))

if(dist_cities[end_city] == float("inf")):
    print(-1)
else:
    print(dist_cities[end_city])