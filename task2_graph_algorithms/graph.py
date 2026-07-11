# Graph representation for a transportation network.
#
# We use an ADJACENCY LIST (a dictionary of lists), not an adjacency
# matrix, because:
#   - Road networks are usually SPARSE (each city connects to a handful
#     of others, not to every other city).
#   - Adjacency list uses O(V + E) memory (V = cities, E = roads).
#   - Adjacency matrix uses O(V^2) memory no matter how few roads exist -
#     wasteful for a sparse graph like a road network.
# The trade-off: checking "is there a road directly from A to B" is
# O(degree of A) with a list, vs O(1) with a matrix. For route planning,
# where we mostly need "what roads leave this city", a list is better.

class Graph:
    def __init__(self, directed=True):
        self.directed = directed
        self.adjacency = {}  # city_id -> list of (neighbor_id, weight)

    def add_city(self, city_id):
        if city_id not in self.adjacency:
            self.adjacency[city_id] = []

    def add_road(self, from_id, to_id, weight):
        self.add_city(from_id)
        self.add_city(to_id)

        self.adjacency[from_id].append((to_id, weight))
        if not self.directed:
            self.adjacency[to_id].append((from_id, weight))

    def get_neighbors(self, city_id):
        return self.adjacency.get(city_id, [])

    def get_all_cities(self):
        return list(self.adjacency.keys())

    def get_all_roads(self):
        # returns a list of (from_id, to_id, weight) for every road
        roads = []
        for from_id in self.adjacency:
            for to_id, weight in self.adjacency[from_id]:
                roads.append((from_id, to_id, weight))
        return roads

    def num_cities(self):
        return len(self.adjacency)

    def num_roads(self):
        return len(self.get_all_roads())


# Runs only when you execute this file directly:
# python task2_graph_algorithms\graph.py
if __name__ == "__main__":
    g = Graph(directed=True)

    # 1=Kathmandu, 2=Pokhara, 3=Butwal, 4=Biratnagar, 5=Dharan
    g.add_road(1, 2, 200)  # Kathmandu -> Pokhara, 200 km
    g.add_road(1, 4, 400)  # Kathmandu -> Biratnagar, 400 km
    g.add_road(2, 3, 80)   # Pokhara -> Butwal, 80 km
    g.add_road(4, 5, 40)   # Biratnagar -> Dharan, 40 km
    g.add_road(3, 4, 350)  # Butwal -> Biratnagar, 350 km

    print("Cities:", g.get_all_cities())
    print("Number of cities:", g.num_cities())
    print("Number of roads:", g.num_roads())

    print("\nAll roads (from, to, weight):")
    for road in g.get_all_roads():
        print(" ", road)

    print("\nNeighbors of city 1 (Kathmandu):", g.get_neighbors(1))
    print("Neighbors of city 5 (Dharan):", g.get_neighbors(5))  # should be empty, nothing leaves Dharan