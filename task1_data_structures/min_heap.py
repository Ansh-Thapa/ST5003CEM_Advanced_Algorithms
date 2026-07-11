# Min-Heap - a priority queue that always gives you the city with the
# SMALLEST distance first. Used later for "which city should I visit next"
# type problems (e.g. Dijkstra's algorithm in Task 2).
#
# Push and pop are both O(log n). Peek (look at the smallest without
# removing it) is O(1).

from city import City


class MinHeap:
    def __init__(self):
        self.data = []  # stored as a plain list, arranged as a tree

    def is_empty(self):
        return len(self.data) == 0

    def peek(self):
        # look at the smallest city without removing it
        if len(self.data) == 0:
            return None
        return self.data[0]

    def push(self, city):
        self.data.append(city)
        self._sift_up(len(self.data) - 1)

    def pop(self):
        # remove and return the city with the smallest distance
        if len(self.data) == 0:
            return None

        smallest = self.data[0]
        last = self.data.pop()  # remove last item from the list

        if len(self.data) > 0:
            self.data[0] = last
            self._sift_down(0)

        return smallest

    def decrease_key(self, city_id, new_distance):
        # lower a city's distance value and move it up the heap if needed
        for i in range(len(self.data)):
            if self.data[i].city_id == city_id:
                if new_distance > self.data[i].distance:
                    return False  # not actually a decrease
                self.data[i].distance = new_distance
                self._sift_up(i)
                return True
        return False

    def _sift_up(self, i):
        # move item at index i up until it's in the right place
        while i > 0:
            parent = (i - 1) // 2
            if self.data[i].distance < self.data[parent].distance:
                self.data[i], self.data[parent] = self.data[parent], self.data[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        # move item at index i down until it's in the right place
        size = len(self.data)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            smallest = i

            if left < size and self.data[left].distance < self.data[smallest].distance:
                smallest = left
            if right < size and self.data[right].distance < self.data[smallest].distance:
                smallest = right

            if smallest == i:
                break

            self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
            i = smallest


# Runs only when you execute this file directly:
# python task1_data_structures\min_heap.py
if __name__ == "__main__":
    heap = MinHeap()

    cities = [
        City(1, "Kathmandu", 0, 0, 1500000, distance=50),
        City(2, "Pokhara", 0, 0, 400000, distance=20),
        City(3, "Biratnagar", 0, 0, 250000, distance=80),
        City(4, "Butwal", 0, 0, 150000, distance=10),
        City(5, "Dharan", 0, 0, 150000, distance=60),
    ]

    print("Pushing cities (with distances)...")
    for c in cities:
        heap.push(c)
        print(f" pushed: {c.name} (distance={c.distance})")

    print("\nPeek (smallest distance city):", heap.peek())

    print("\nPopping all cities in order of smallest distance first:")
    while not heap.is_empty():
        print(" ", heap.pop())

    print("\nHeap empty now:", heap.is_empty())

    print("\nTesting decrease_key...")
    heap2 = MinHeap()
    heap2.push(City(1, "A", 0, 0, 100, distance=50))
    heap2.push(City(2, "B", 0, 0, 100, distance=30))
    heap2.push(City(3, "C", 0, 0, 100, distance=70))
    print("Before decrease_key, smallest is:", heap2.peek())
    heap2.decrease_key(3, 5)  # city C's distance drops to 5
    print("After decreasing city C's distance to 5, smallest is:", heap2.peek())