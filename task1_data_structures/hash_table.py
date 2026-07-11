# Hash Table - stores cities keyed by city_id for very fast lookup.
#
# Average case: insert/search/delete are all O(1).
# Worst case: if many cities hash to the same "bucket" (a collision), it
# can slow down to O(n). We handle collisions using "chaining" - each
# bucket is just a small list of cities that landed there.
#
# The table automatically grows (doubles) when it starts getting too full,
# to keep lookups fast.

from city import City

STARTING_SIZE = 8
GROW_WHEN_FULLER_THAN = 0.75  # if more than 75% full, grow the table


class HashTable:
    def __init__(self, capacity=STARTING_SIZE):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]  # list of empty lists
        self.size = 0

    def _hash(self, city_id):
        # turns a city_id into a bucket index
        return hash(city_id) % self.capacity

    def insert(self, city):
        bucket = self.buckets[self._hash(city.city_id)]

        for i in range(len(bucket)):
            if bucket[i].city_id == city.city_id:
                bucket[i] = city  # already exists, just update
                return

        bucket.append(city)
        self.size += 1

        if self.size / self.capacity > GROW_WHEN_FULLER_THAN:
            self._grow()

    def search(self, city_id):
        bucket = self.buckets[self._hash(city_id)]
        for city in bucket:
            if city.city_id == city_id:
                return city
        return None

    def delete(self, city_id):
        bucket = self.buckets[self._hash(city_id)]
        for i in range(len(bucket)):
            if bucket[i].city_id == city_id:
                bucket.pop(i)
                self.size -= 1
                return True
        return False

    def _grow(self):
        # double the capacity and re-insert everything (rehash)
        old_buckets = self.buckets
        self.capacity = self.capacity * 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0

        for bucket in old_buckets:
            for city in bucket:
                self.insert(city)

    def load_factor(self):
        # how "full" the table is (used for analysis/report)
        return self.size / self.capacity


# Runs only when you execute this file directly:
# python task1_data_structures\hash_table.py
if __name__ == "__main__":
    table = HashTable(capacity=4)

    cities = [
        City(1, "Kathmandu", 0, 0, 1500000),
        City(2, "Pokhara", 0, 0, 400000),
        City(3, "Biratnagar", 0, 0, 250000),
        City(4, "Butwal", 0, 0, 150000),
        City(5, "Dharan", 0, 0, 150000),
    ]

    print("Inserting cities (starting capacity = 4)...")
    for c in cities:
        table.insert(c)
        print(f" inserted: {c.name} (size={table.size}, capacity={table.capacity})")

    print("\nSearch for id 3:", table.search(3))
    print("Search for id 999:", table.search(999))

    print("\nDeleting id 3...")
    table.delete(3)
    print("Search for id 3 after delete:", table.search(3))

    print("\nFinal size:", table.size)
    print("Final capacity:", table.capacity)
    print("Load factor:", round(table.load_factor(), 2))