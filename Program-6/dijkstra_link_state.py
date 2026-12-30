# Link State Routing using Dijkstra's Algorithm
import heapq

# cost of every link in the network (each link works in both directions)
links = [
    ("A", "B", 4), ("B", "C", 8), ("C", "D", 7), ("C", "F", 4),
    ("D", "E", 9), ("D", "F", 14), ("E", "F", 10), ("F", "G", 2),
]

# build the complete topology: router -> {neighbour: cost}
network = {}
for a, b, cost in links:
    network.setdefault(a, {})[b] = cost
    network.setdefault(b, {})[a] = cost


def dijkstra(source):
    dist = {router: float("inf") for router in network}
    prev = {router: None for router in network}
    dist[source] = 0
    done = []                               # routers in the order they are fixed
    queue = [(0, source)]
    while queue:
        d, router = heapq.heappop(queue)    # nearest router not yet fixed
        if router in done:
            continue
        done.append(router)
        for neighbour, cost in network[router].items():
            if d + cost < dist[neighbour]:
                dist[neighbour] = d + cost
                prev[neighbour] = router
                heapq.heappush(queue, (d + cost, neighbour))
    return dist, prev, done


def path_to(router, prev):
    path = router
    while prev[router] is not None:
        router = prev[router]
        path = router + " -> " + path
    return path


print("LINK STATE ROUTING - DIJKSTRA'S ALGORITHM")
print("Network Nodes:", " ".join(sorted(network)))
source = input("Enter source node (A-G): ").strip().upper()

if source not in network:
    print("Invalid source node")
else:
    dist, prev, done = dijkstra(source)
    print("Order of visiting:", " ".join(done))
    print("\nShortest paths from router", source)
    print(f"{'Destination':<13}{'Cost':<7}Shortest Path")
    print("-" * 46)
    for router in sorted(network):
        print(f"{router:<13}{dist[router]:<7}{path_to(router, prev)}")
