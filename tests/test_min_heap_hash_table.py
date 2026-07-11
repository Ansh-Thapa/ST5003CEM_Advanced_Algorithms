import sys
import os
import random

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task1_data_structures"))

from city import City
from min_heap import MinHeap
from hash_table import HashTable


def make_city(i, distance=None):
    if distance is None:
        distance = float(i)
    return City(i, f"City{i}", 0.0, 0.0, 1000 * i, distance=distance)


def test_heap_pop_order():
    heap = MinHeap()
    distances = [5, 3, 8, 1, 9, 2]
    for i, d in enumerate(distances):
        heap.push(make_city(i, distance=d))

    popped = []
    while not heap.is_empty():
        popped.append(heap.pop().distance)

    assert popped == sorted(distances)


def test_heap_decrease_key():
    heap = MinHeap()
    heap.push(make_city(0, distance=10))
    heap.push(make_city(1, distance=20))
    heap.push(make_city(2, distance=30))

    assert heap.decrease_key(2, 1) is True  # city 2 now has distance 1
    assert heap.pop().city_id == 2
    assert heap.decrease_key(999, 0) is False  # doesn't exist


def test_hash_table_insert_search_delete():
    table = HashTable(capacity=4)
    n = 100
    for i in range(n):
        table.insert(make_city(i))

    assert table.size == n
    assert table.search(0).city_id == 0
    assert table.search(99).city_id == 99
    assert table.search(-1) is None

    assert table.delete(50) is True
    assert table.search(50) is None
    assert table.size == n - 1
    assert table.delete(-1) is False


def test_hash_table_grows_and_stays_correct():
    table = HashTable(capacity=4)
    for i in range(500):
        table.insert(make_city(i))

    assert table.size == 500
    assert table.load_factor() <= 0.75

    for i in random.sample(range(500), 20):
        assert table.search(i).city_id == i


if __name__ == "__main__":
    test_heap_pop_order()
    test_heap_decrease_key()
    test_hash_table_insert_search_delete()
    test_hash_table_grows_and_stays_correct()
    print("All MinHeap/HashTable tests passed.")