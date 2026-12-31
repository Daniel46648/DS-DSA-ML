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

    #storing is the way to go
    def __invert_tree(self, node):
        if node is None:
            return None
        temp = node.left
        node.left = self.__invert_tree(node.right)
        node.right = self.__invert_tree(temp)
        return node

    def invert(self):
        self.root = self.__invert_tree(self.root)

    def __max_depth(self, current_node):
        if current_node is None:
            return 0
        max_left = self.__max_depth(current_node.left)
        max_right = self.__max_depth(current_node.right)
        return 1 + max(max_left, max_right)

    def max_depth(self):
        return self.__max_depth(self.root)

    def __balanced_height(self, current_node):
        if current_node is None:
            return 0

        #upward immediately if left subtree is unbalanced
        height_left = self.__balanced_height(current_node.left)
        if height_left == -1:
            return -1

        #upward immediately if right subtree is unbalanced
        height_right = self.__balanced_height(current_node.right)
        if height_right == -1:
            return -1

        if height_left - height_right > 1 or height_right - height_left > 1:
            return -1
        return 1 + max(height_left, height_right)

    def is_balanced(self):
        return self.__balanced_height(self.root) != -1

    def __height(self, current_node):
        if current_node is None:
            return 0
        r = self.__height(current_node.right)
        l = self.__height(current_node.left)

        # keep track of the current longest
        self.longest = max(l + r, self.longest)
        return 1 + max(l, r)

    def diameter(self):
        self.longest = 0
        self.__height(self.root)
        return self.longest

    #Comparision before variables
    def __range_sum(self, current_node, low, high):
        if current_node is None:
            return 0
        if current_node.value < low:
            return self.__range_sum(currrent_node.right, low, high)
        if currrent_node.value > high:
            return self.__range_sum(current_node.left, low, high)
        sumleft = self.__range_sum(current_node.left, low, high)
        sumright = self.__range_sum(current_node.right, low, high)
        return current_node.value + sumright + sumleft

        def range_sum(self, low, high):
            return self.__range_sum(self.root, low, high)

#Tree Traversel BFS and DFS

    #BFS (Queue)
    def BFS(self):
        current_node = self.root
        queue = []
        results = []
        queue.append(current_node)

        while len(queue) > 0:
            current_node = queue.pop(0)
            results.append(current_node.value)
            if current_node.left is not None:
                queue.append(current_node.left)
            if current_node.right is not None:
                queue.append(current_node.right)
        return results

    #DFS (Stack, Recursion)

    #PreOrder
    def dfs_pre_order(self):
        results = []
        def traverse(current_node):
            results.append(current_node.value)
            if current_node.left is not None:
                traverse(current_node.left)
            if currenet_node.right is not None:
                traverse(current_node.right)
        traverse(self.root)
        return results

    #PostOrder
    def dfs_post_order(self):
        results = []
        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            if currenet_node.right is not None:
                traverse(current_node.right)
            results.append(current_node.value)
        traverse(self.root)
        return results

    #InOrder
    def dfs_in_order(self):
        results = []
        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            results.append(current_node.value)
            if currenet_node.right is not None:
                traverse(current_node.right)
        traverse(self.root)
        return results


    def is_valid_bst(self):
        values = self.dfs_in_order()
        for i in range(1, len(values)):
            if values[i] <= values[i - 1]:
                return False
        return True

    #Checking outside helper method, 0-based indexing, edge cases
    def kth_smallest(self, k):
        if self.root is None:
            return None
        results = []

        def traverse(current_node):
            if current_node.left is not None:
                traverse(current_node.left)
            results.append(current_node.value)
            if current_node.right is not None:
                traverse(current_node.right)

        traverse(self.root)
        if k < 1:
            return None
        if k > len(results):
            return None
        return results[k - 1]

    #important is the traversion order
    def right_side_view(self):
        result = []
        def dfs_pre_order(current_node, level):
            if current_node is None:
                return None
            if level > len(result):
                result.append(current_node.value)
            if current_node.right is not None:
                dfs_pre_order(current_node.right, level + 1)
            if current_node.left is not None:
                dfs_pre_order(current_node.left, level + 1)
        dfs_pre_order(self.root, 1)
        return result

    #float("inf")
    #O(N) space, suboptimal
    def min_difference(self):
        smallestdiff = float("inf")
        nums = self.dfs_in_order()
        for i in range(1, len(nums)):
            if nums[i] - nums[i - 1] < smallestdiff:
                smallestdiff = nums[i] - nums[i - 1]
        return smallestdiff

    #O(1) space, optimal approach
    def min_diff(self):
        smallest = float("inf")
        prev = None

        def dfs_i_o(current_node):
            nonlocal smallest, prev
            if current_node is None:
                return

            #go to the complete left
            dfs_i_o(current_node.left)

            if prev is not None:
                diff = current_node.value - prev
                if diff < smallest:
                    smallest = diff
            prev = current_node.value

            #go to the complete right
            dfs_i_o(current_node.right)
        dfs_i_o(self.root)
        return smallest
