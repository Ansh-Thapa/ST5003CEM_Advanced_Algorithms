# AVL Tree - a self-balancing version of the BST.
#
# Problem with a plain BST: if you insert cities in sorted order (or close
# to it), the tree turns into a straight line and search/insert/delete
# become slow - O(n) instead of O(log n).
#
# AVL fixes this: after every insert/delete, it checks if one side of the
# tree got too much taller than the other side, and if so, it "rotates"
# nodes around to rebalance. This keeps the tree height at O(log n) no
# matter what order you insert cities in.

from city import City


class Node:
    def __init__(self, city):
        self.city = city
        self.left = None
        self.right = None
        self.height = 1  # height of a single node (leaf) is 1


def get_height(node):
    if node is None:
        return 0
    return node.height


def get_balance(node):
    # balance = height of left side - height of right side
    # 0 or +-1 is fine. +2 or -2 means the tree needs rebalancing.
    if node is None:
        return 0
    return get_height(node.left) - get_height(node.right)


def update_height(node):
    node.height = 1 + max(get_height(node.left), get_height(node.right))


def rotate_right(y):
    # used when the left side is too tall
    x = y.left
    temp = x.right

    x.right = y
    y.left = temp

    update_height(y)
    update_height(x)
    return x  # x is now the new top of this subtree


def rotate_left(x):
    # used when the right side is too tall
    y = x.right
    temp = y.left

    y.left = x
    x.right = temp

    update_height(x)
    update_height(y)
    return y  # y is now the new top of this subtree


def rebalance(node):
    update_height(node)
    balance = get_balance(node)

    # left side too tall
    if balance > 1:
        if get_balance(node.left) < 0:
            node.left = rotate_left(node.left)  # left-right case
        return rotate_right(node)

    # right side too tall
    if balance < -1:
        if get_balance(node.right) > 0:
            node.right = rotate_right(node.right)  # right-left case
        return rotate_left(node)

    return node  # already balanced, nothing to do


class AVLTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, city):
        self.root, inserted = self._insert(self.root, city)
        if inserted:
            self.size += 1

    def _insert(self, node, city):
        if node is None:
            return Node(city), True

        if city.city_id == node.city.city_id:
            node.city = city  # already exists, just update
            return node, False
        elif city.city_id < node.city.city_id:
            node.left, inserted = self._insert(node.left, city)
        else:
            node.right, inserted = self._insert(node.right, city)

        return rebalance(node), inserted

    def search(self, city_id):
        current = self.root
        while current is not None:
            if city_id == current.city.city_id:
                return current.city
            elif city_id < current.city.city_id:
                current = current.left
            else:
                current = current.right
        return None

    def delete(self, city_id):
        self.root, was_deleted = self._delete(self.root, city_id)
        if was_deleted:
            self.size -= 1
        return was_deleted

    def _delete(self, node, city_id):
        if node is None:
            return None, False

        if city_id < node.city.city_id:
            node.left, was_deleted = self._delete(node.left, city_id)
        elif city_id > node.city.city_id:
            node.right, was_deleted = self._delete(node.right, city_id)
        else:
            was_deleted = True
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True

            # two children: replace with smallest city in the right subtree
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.city = successor.city
            node.right, _ = self._delete(node.right, successor.city.city_id)

        if node is None:
            return None, was_deleted
        return rebalance(node), was_deleted

    def inorder(self):
        result = []

        def walk(node):
            if node is None:
                return
            walk(node.left)
            result.append(node.city)
            walk(node.right)

        walk(self.root)
        return result

    def height(self):
        # AVL height is always small (O(log n)), so recursion here is safe
        return get_height(self.root) - 1 if self.root else -1

    def is_balanced(self):
        # checks that every node follows the AVL rule (used in tests)
        def check(node):
            if node is None:
                return True
            if abs(get_balance(node)) > 1:
                return False
            return check(node.left) and check(node.right)

        return check(self.root)


# Runs only when you execute this file directly:
# python task1_data_structures\avl_tree.py
if __name__ == "__main__":
    tree = AVLTree()

    print("Inserting cities 1 to 10 in SORTED order (this breaks a plain BST)...")
    for i in range(1, 11):
        tree.insert(City(i, f"City{i}", 0.0, 0.0, i * 1000))

    print("\nSize:", tree.size)
    print("Height:", tree.height(), "(a plain BST would have height 9 here - a straight line)")
    print("Is balanced:", tree.is_balanced())

    print("\nSorted by city_id:")
    for c in tree.inorder():
        print(" ", c)

    print("\nSearch for id 5:", tree.search(5))
    print("Search for id 999:", tree.search(999))

    print("\nDeleting id 5...")
    tree.delete(5)
    print("Search for id 5 after delete:", tree.search(5))
    print("Still balanced after delete:", tree.is_balanced())

    print("\nFinal size:", tree.size)