import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "task1_data_structures"))

from city import City
from bst import BST


def make_city(i):
    return City(i, f"City{i}", 0.0, 0.0, 1000 * i)


def test_insert_and_search():
    tree = BST()
    for i in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(make_city(i))
    assert tree.size == 7
    assert tree.search(40).name == "City40"
    assert tree.search(999) is None


def test_inorder_is_sorted():
    tree = BST()
    for i in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(make_city(i))
    ids = [c.city_id for c in tree.inorder()]
    assert ids == sorted(ids)


def test_delete_leaf():
    tree = BST()
    for i in [50, 30, 70]:
        tree.insert(make_city(i))
    assert tree.delete(30) is True
    assert tree.search(30) is None
    assert tree.size == 2


def test_delete_node_with_two_children():
    tree = BST()
    for i in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(make_city(i))
    assert tree.delete(50) is True
    assert tree.search(50) is None
    ids = [c.city_id for c in tree.inorder()]
    assert ids == sorted(ids)
    assert tree.size == 6


def test_delete_nonexistent():
    tree = BST()
    tree.insert(make_city(10))
    assert tree.delete(999) is False


if __name__ == "__main__":
    test_insert_and_search()
    test_inorder_is_sorted()
    test_delete_leaf()
    test_delete_node_with_two_children()
    test_delete_nonexistent()
    print("All BST tests passed.")