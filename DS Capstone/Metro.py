from collections import defaultdict, deque
import heapq


class MetroSystem:
    def __init__(self):
        self.graph = defaultdict(list)

    # Add Station
    def add_station(self, station):
        self.graph[station]
        print(f"\n Station '{station}' added successfully.")

    # Add Route
    def add_route(self, source, destination, distance):
        self.graph[source].append((destination, distance))
        self.graph[destination].append((source, distance))

        print(f"\n Route added between {source} and {destination}")

    # Display Metro Map
    def display_map(self):
        print("\n========== METRO MAP ==========")

        for station in self.graph:
            print(f"\n{station} --> ", end="")

            for neighbor, distance in self.graph[station]:
                print(f"[{neighbor} : {distance} km]", end=" ")

        print("\n")

    # BFS -> Minimum Stops
    def minimum_stops(self, start, end):

        queue = deque([start])
        visited = set()
        parent = {}

        visited.add(start)

        while queue:
            current = queue.popleft()

            if current == end:
                break

            for neighbor, _ in self.graph[current]:

                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    queue.append(neighbor)

        if end not in visited:
            print("\n No route found.")
            return

        path = []
        temp = end

        while temp != start:
            path.append(temp)
            temp = parent[temp]

        path.append(start)
        path.reverse()

        print("\n========== MINIMUM STOPS ==========")
        print(" -> ".join(path))
        print(f"Total Stops: {len(path) - 1}")

    # Dijkstra -> Shortest Distance
    def shortest_distance(self, start, end):

        distances = {
            station: float('inf')
            for station in self.graph
        }

        distances[start] = 0

        parent = {}

        pq = [(0, start)]

        while pq:

            current_distance, current_station = heapq.heappop(pq)

            for neighbor, weight in self.graph[current_station]:

                distance = current_distance + weight

                if distance < distances[neighbor]:

                    distances[neighbor] = distance
                    parent[neighbor] = current_station

                    heapq.heappush(
                        pq,
                        (distance, neighbor)
                    )

        if distances[end] == float('inf'):
            print("\n No route found.")
            return

        path = []
        temp = end

        while temp != start:
            path.append(temp)
            temp = parent[temp]

        path.append(start)
        path.reverse()

        print("\n========== SHORTEST DISTANCE ==========")
        print(" -> ".join(path))
        print(f"Total Distance: {distances[end]} km")

    # DFS Traversal
    def dfs_helper(self, station, visited):

        visited.add(station)
        print(station, end=" ")

        for neighbor, _ in self.graph[station]:

            if neighbor not in visited:
                self.dfs_helper(neighbor, visited)

    def dfs(self, start):

        visited = set()

        print("\n========== DFS TRAVERSAL ==========")

        self.dfs_helper(start, visited)

        print()


metro = MetroSystem()

# Preloaded Stations
stations = ["A", "B", "C", "D", "E", "F"]

for station in stations:
    metro.add_station(station)

# Preloaded Routes
metro.add_route("A", "B", 5)
metro.add_route("A", "C", 10)
metro.add_route("B", "D", 3)
metro.add_route("C", "D", 2)
metro.add_route("D", "E", 4)
metro.add_route("E", "F", 6)


while True:

    print("\n")
    print("===================================")
    print("     METRO NAVIGATION SYSTEM")
    print("===================================")

    print("1. Display Metro Map")
    print("2. Find Shortest Distance")
    print("3. Find Minimum Stops")
    print("4. DFS Traversal")
    print("5. Add Station")
    print("6. Add Route")
    print("0. Exit")

    choice = input("\nEnter Your Choice: ")

    # Display Map
    if choice == "1":
        metro.display_map()

    # Shortest Distance
    elif choice == "2":

        start = input("Enter Source Station: ").upper()
        end = input("Enter Destination Station: ").upper()

        if start not in metro.graph or end not in metro.graph:
            print("\n Invalid Station.")
        else:
            metro.shortest_distance(start, end)

    # Minimum Stops
    elif choice == "3":

        start = input("Enter Source Station: ").upper()
        end = input("Enter Destination Station: ").upper()

        if start not in metro.graph or end not in metro.graph:
            print("\n Invalid Station.")
        else:
            metro.minimum_stops(start, end)

    # DFS
    elif choice == "4":

        start = input("Enter Starting Station: ").upper()

        if start not in metro.graph:
            print("\n Invalid Station.")
        else:
            metro.dfs(start)

    # Add Station
    elif choice == "5":

        station = input("Enter Station Name: ").upper()

        metro.add_station(station)

    # Add Route
    elif choice == "6":

        source = input("Enter Source Station: ").upper()
        destination = input("Enter Destination Station: ").upper()

        distance = int(input("Enter Distance (km): "))

        metro.add_route(source, destination, distance)

    # Exit
    elif choice == "0":

        print("\n Program Ended Successfully.")
        break

    else:
        print("\n Invalid Choice. Please try again.")