class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

"""full is when each node points to either 0 or 2 Nodes
perfect is when the tree is completely symmetrical, a complete
tree is when you fill the tree from left to right with no gap
a parent has 2 child nodes, 2 child nodes from the same parent
are called sibling, child nodes can also be parents, there cant
be a Node with 2 parent Nodes, a Node without children is called leaf"""

#BST
class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        new_node = Node(value)
        if self.root is None:
            self.root = new_node
            return True

        temp = self.root
        while True:
            if new_node.value == temp.value:
                return False

            if new_node.value < temp.value:
                if temp.left is None:
                    temp.left = new_node
                    return True
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return True
                temp = temp.right

    def contains(self, value):
        temp = self.root
        while temp:
            if temp.value == value:
                return True
            if value < temp.value:
                temp = temp.left
            else:
                temp = temp.right
        return False

    def min_value(self, current_node):
        while current_node.left is not None:
            current_node = current_node.left
        return current_node.value

    def __r_contains(self, current_node, value):
        if current_node == None:
            return False
        if value < current_node.value:
            return self.__r_contains(current_node.left, value)
        elif value == current_node.value:
            return True
        elif value > current_node.value:
            return self.__r_contains(current_node.right, value)

    def r_contains(self, value):
        return self.__r_contains(self.root, value)

    def __r_insert(self, current_node, value):
        if current_node is None:
            return Node(value)
        if current_node.value < value:
            current_node.right = self.__r_insert(current_node.right, value)
        if current_node.value > value:
            current_node.left = self.__r_insert(current_node.left, value)
        return current_node

    def r_insert(self, value):
        if self.root == None:
            self.root = Node(value)
        self.__r_insert(self.root, value)


    #rBST Relies a lot on Pythons Garbage Collection
    def __delete_node(self, current_node, value):
        if current_node is None:
            return None
        if value < current_node.value:
            current_node.left = self.__delete_node(current_node.left, value)
        elif value > current_node.value:
            current_node.right = self.__delete_node(current_node.right, value)
        else:
            if current_node.left is None and current_node.right is None:
                return None
            elif current_node.left is None:
                current_node = current_node.right
            elif current_node.right is None:
                current_node = current_node.left
            else:
                sub_tree_min = self.min_value(current_node.right)
                current_node.value = sub_tree_min
                current_node.right = self.__delete_node(current_node.right, sub_tree_min)
        return current_node

    def delete_node(self, value):
        self.root = self.__delete_node(self.root, value)


    def __sorted_list_to_bst(self, nums, left, right):
        if left > right:
            return None
        mid = (left + right) // 2
        current = Node(nums[mid])
        current.left = self.__sorted_list_to_bst(nums, left, mid - 1)
        current.right = self.__sorted_list_to_bst(nums, mid + 1, right)
        return current

    def sorted_list_to_bst(self, nums):
        self.root = self.__sorted_list_to_bst(nums, 0, len(nums) - 1)
