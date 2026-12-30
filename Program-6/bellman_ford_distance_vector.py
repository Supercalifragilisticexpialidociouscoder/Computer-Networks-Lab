# Distance Vector Routing using the Bellman-Ford Algorithm
INF = float("inf")
routers = ["A", "B", "C", "D", "E", "F", "G"]

links = [
    ("A", "B", 4), ("A", "C", 5), ("B", "C", 1), ("B", "D", 7), ("C", "D", 3),
    ("C", "E", 6), ("D", "E", 2), ("D", "F", 4), ("E", "F", 1), ("F", "G", 2),
]
# links are bidirectional, so add the reverse of every link
edges = links + [(b, a, cost) for a, b, cost in links]


def bellman_ford(source):
    dist = {r: INF for r in routers}
    prev = {r: None for r in routers}
    dist[source] = 0
    rounds = 0
    for i in range(len(routers) - 1):       # at most V-1 rounds
        changed = False
        for u, v, cost in edges:
            if dist[u] + cost < dist[v]:    # shorter route to v through u
                dist[v] = dist[u] + cost
                prev[v] = u
                changed = True
        if not changed:
            break
        rounds += 1
    # if a distance can still be reduced, there is a negative cycle
    for u, v, cost in edges:
        if dist[u] + cost < dist[v]:
            return None, None, rounds
    return dist, prev, rounds


def get_path(router, prev):
    path = [router]
    while prev[path[0]] is not None:
        path.insert(0, prev[path[0]])
    return path


print("DISTANCE VECTOR ROUTING - BELLMAN-FORD ALGORITHM")
print("Network Nodes:", " ".join(routers))
source = input("Enter source node (A-G): ").strip().upper()

if source not in routers:
    print("Invalid source node")
else:
    dist, prev, rounds = bellman_ford(source)
    if dist is None:
        print("Network contains a negative-weight cycle")
    else:
        print("Rounds needed:", rounds)
        print("\nDistance Vector Routing Table for Router", source)
        print(f"{'Destination':<13}{'Cost':<7}{'Next Hop':<10}Shortest Path")
        print("-" * 58)
        for r in routers:
            path = get_path(r, prev)
            hop = path[1] if len(path) > 1 else "-"
            print(f"{r:<13}{dist[r]:<7}{hop:<10}{' -> '.join(path)}")
