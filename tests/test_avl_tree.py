import sys
import os
import random
import math

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task1_data_structures"))

from city import City
from avl_tree import AVLTree


def make_city(i):
    return City(i, f"City{i}", 0.0, 0.0, 1000 * i)


def test_sorted_insert_stays_balanced():
    # A plain BST turns into a straight line with sorted input.
    # AVL must NOT do that - height should stay small.
    tree = AVLTree()
    n = 1000
    for i in range(n):
        tree.insert(make_city(i))
    assert tree.is_balanced()
    assert tree.height() <= 1.44 * math.log2(n + 2)


def test_search_and_inorder():
    tree = AVLTree()
    ids = list(range(200))
    random.shuffle(ids)
    for i in ids:
        tree.insert(make_city(i))
    assert tree.size == 200
    assert tree.search(0).city_id == 0
    assert tree.search(199).city_id == 199
    assert tree.search(-1) is None
    assert [c.city_id for c in tree.inorder()] == sorted(ids)


def test_delete_maintains_balance():
    tree = AVLTree()
    ids = list(range(300))
    random.shuffle(ids)
    for i in ids:
        tree.insert(make_city(i))

    random.shuffle(ids)
    for i in ids[:150]:
        assert tree.delete(i) is True
        assert tree.is_balanced()

    assert tree.size == 150
    assert tree.delete(99999) is False


if __name__ == "__main__":
    test_sorted_insert_stays_balanced()
    test_search_and_inorder()
    test_delete_maintains_balance()
    print("All AVL tests passed.")