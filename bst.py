from stack import Stack

# This structure represents a single node in a BST.
class BSTNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# This structure represents an entire BST.
# We only need a reference to the root node of the tree.
class BST:
    def __init__(self):
        self.root = None


    def is_empty(self):
        return self.root is None


    # Helper function to generate a single BST node containing a given value.
    def _bst_node_create(self, val):
        return BSTNode(val)


    # Helper function to insert a given value into a subtree of a BST rooted at n.
    # Operates recursively.
    #
    # Returns the root of the given subtree, modified to contain a new node.
    def _bst_subtree_insert(self, val, n):
        if n is None:
            # If n is None, we've reached a place to insert val.
            return self._bst_node_create(val)

        elif val < n.val:
            # Insert into left subtree.
            n.left = self._bst_subtree_insert(val, n.left)

        else:
            # Insert into right subtree.
            n.right = self._bst_subtree_insert(val, n.right)

        # Return the subtree root.
        return n


    def insert(self, val):
        # Insert val starting at the root.
        self.root = self._bst_subtree_insert(val, self.root)


    # Helper function to return the minimum value in a subtree.
    def _bst_subtree_min_val(self, n):
        # Minimum is the leftmost node.
        while n.left is not None:
            n = n.left
        return n.val


    def contains(self, val):
        # Iteratively search for val.
        cur = self.root
        while cur is not None:
            if val == cur.val:
                return True
            elif val < cur.val:
                cur = cur.left
            else:
                cur = cur.right

        # Reached a leaf without finding val.
        return False

    # Helper function to remove a given value from a subtree.
    #
    # Returns the potentially new root of the subtree.
    def _bst_subtree_remove(self, val, n):
        if n is None:
            # Reached a leaf without finding val.
            return None

        elif val < n.val:
            # Remove from left subtree.
            n.left = self._bst_subtree_remove(val, n.left)
            return n

        elif val > n.val:
            # Remove from right subtree.
            n.right = self._bst_subtree_remove(val, n.right)
            return n

        else:
            # Found node with value val.
            if n.left is not None and n.right is not None:
                # Node has 2 children.
                # Replace with inorder successor (min of right subtree).
                successor_val = self._bst_subtree_min_val(n.right)
                n.val = successor_val
                n.right = self._bst_subtree_remove(successor_val, n.right)
                return n

            elif n.left is not None:
                # Node has only left child.
                return n.left

            elif n.right is not None:
                # Node has only right child.
                return n.right

            else:
                # Node has no children.
                return None


    def remove(self, val):
        # Remove val starting at the root.
        self.root = self._bst_subtree_remove(val, self.root)


    # Python frees memory automatically, but this will 
    def free(self):
        # Remove nodes until empty.
        while not self.is_empty():
            self.remove(self.root.val)

# ---------------------------------------------------------------------------
# Below are the functions and structures you'll implement in this assignment.
# ---------------------------------------------------------------------------
#
# First, we have three functions that take a BST as input. They are not methods
# that are part of the BST, but separate utility functions:
#


# This function should return the total number of elements stored in a given BST.
#
# Params:
#   bst - the BST whose elements are to be counted
#
# Return:
#   Should return the total number of elements stored in bst.
def bst_size(bst):
    return 0


# This function should return the height of a given BST, which is the maximum
# depth of any node in the tree (i.e. the number of edges in the path from
# the root to that node).  Note that the height of an empty tree is -1 by
# convention.
#
# Params:
#   bst - the BST whose height is to be computed
#
# Return:
#   Should return the height of bst.
def bst_height(bst):
    return 0


# This function should determine whether a given BST contains a path from the
# root to a leaf in which the node values sum to a specified value.
#
# Params:
#   sum - the value to search for among the path sums of bst
#   bst - the BST whose paths sums to search
#
# Return:
#   Should return True if bst contains a path from the root to a leaf in which
#   the values of the nodes add up to sum.  Should return False otherwise.
def bst_path_sum(sum_value, bst):
    return False

#
# Next we have the BSTIterator that is to traverse the BST
#


# This is the structure you will use to create an in-order BST iterator.
# It is up to you how to define this structure and any helper functions
class BSTIterator:
    def __init__(self, bst):
        # Placeholder: iterator initialization goes here.
        pass


    # This function should initialize a new in-order BST iterator
    # given a specific BST over which to iterate.
    #
    # Params:
    #   bst - the BST over which to perform in-order iteration.  May not be None.
    #
    # Return:
    #   Should return a new in-order BST iterator, initialized so that the first
    #   value returned by bst_iterator_next() is the first in-order value in bst
    #   (i.e. the leftmost value in the tree).
    def bst_iterator_create(bst):
        return None


    # This function should free all memory allocated to a BST iterator.
    #
    # Params:
    #   iter - the iterator whose memory is to be freed.  May not be None.
    def bst_iterator_free(iter_obj):
        pass


    # This function should return True if there is at least one more node to visit
    # in the in-order iteration of the BST represented by a given iterator.  If
    # there are no more nodes to visit, it should return False.
    #
    # Params:
    #   iter - the iterator to be checked for more values.  May not be None.
    def has_next(iter_obj):
        return False


    # This function should return the next value in the in-order iteration of the
    # BST represented by a given iterator.
    #
    # Params:
    #   iter - the iterator whose next value is to be returned.  May not be None
    #     and must have at least one more value to be returned.
    def next(iter_obj):
        return 0


