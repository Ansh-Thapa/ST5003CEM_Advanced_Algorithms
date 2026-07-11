# Binary Search Tree (BST) storing cities, ordered by city_id.
#
# Insert/search/delete are usually fast (O(log n)) but can become slow
# (O(n)) if cities are inserted in sorted order, because the tree turns
# into a straight line instead of staying balanced. AVL tree (next file)
# fixes this problem.

from city import City


class Node:
    def __init__(self, city):
        self.city = city
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, city):
        if self.root is None:
            self.root = Node(city)
            self.size += 1
            return

        current = self.root
        while True:
            if city.city_id == current.city.city_id:
                current.city = city  # same id already exists, just update it
                return
            elif city.city_id < current.city.city_id:
                if current.left is None:
                    current.left = Node(city)
                    self.size += 1
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(city)
                    self.size += 1
                    return
                current = current.right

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
            return node, was_deleted
        elif city_id > node.city.city_id:
            node.right, was_deleted = self._delete(node.right, city_id)
            return node, was_deleted
        else:
            # found the node to delete
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True

            # node has two children: find the smallest city in the right subtree
            successor = node.right
            while successor.left is not None:
                successor = successor.left

            node.city = successor.city
            node.right, _ = self._delete(node.right, successor.city.city_id)
            return node, True

    def inorder(self):
        # returns all cities sorted by city_id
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
        # counts how many levels deep the tree goes (used to compare with AVL later)
        if self.root is None:
            return -1

        stack = [(self.root, 0)]
        max_depth = -1
        while stack:
            node, depth = stack.pop()
            if depth > max_depth:
                max_depth = depth
            if node.left:
                stack.append((node.left, depth + 1))
            if node.right:
                stack.append((node.right, depth + 1))
        return max_depth


# This part only runs when you execute this file directly
# (python task1_data_structures\bst.py) - it will NOT run when
# another file does "from bst import BST".
if __name__ == "__main__":
    tree = BST()

    cities = [
        City(50, "Kathmandu", 27.7, 85.3, 1500000),
        City(30, "Pokhara", 28.2, 83.9, 400000),
        City(70, "Biratnagar", 26.4, 87.2, 250000),
        City(20, "Butwal", 27.7, 83.4, 150000),
        City(40, "Dharan", 26.8, 87.2, 150000),
    ]

    print("Inserting cities...")
    for c in cities:
        tree.insert(c)
        print(" inserted:", c)

    print("\nSize:", tree.size)
    print("Height:", tree.height())

    print("\nSorted by city_id:")
    for c in tree.inorder():
        print(" ", c)

    print("\nSearch for id 30:", tree.search(30))
    print("Search for id 999:", tree.search(999))

    print("\nDeleting id 30...")
    tree.delete(30)
    print("Search for id 30 after delete:", tree.search(30))

    print("\nFinal size:", tree.size)