from sys import stdin 
import heapq

amount_vil = int(stdin.readline())

graph_vil = {i : [] for i in range(1, amount_vil + 1)}

start_vil, end_vil = map(int, stdin.readline().split())
amount_trips = int(stdin.readline())

for _ in range(amount_trips):
    vil_from, departure_time, vil_to, arrival_time = map(int, stdin.readline().split())
    graph_vil[vil_from].append((vil_to, departure_time, arrival_time))

time_to_vil = {vil : float("inf") for vil in graph_vil}
time_to_vil[start_vil] = 0
heap_next_path = []
heapq.heappush(heap_next_path, (0, start_vil))

while(heap_next_path):
    cur_time, cur_vil = heapq.heappop(heap_next_path)

    if(cur_vil == end_vil):
        break

    if(cur_time > time_to_vil[cur_vil]):
        continue

    for close_vil, departure_time, arrival_time in graph_vil[cur_vil]:
        if(departure_time >= cur_time):
            new_time = arrival_time

            if(new_time < time_to_vil[close_vil]):
                time_to_vil[close_vil] = new_time
                heapq.heappush(heap_next_path, (new_time, close_vil))

if(time_to_vil[end_vil] == float("inf")):
    print(-1)
else:
    print(time_to_vil[end_vil])