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

# Helper: recursively count nodes in a subtree rooted at node n.
def _size_helper(n):
    if n is None:
        return 0
    return 1 + _size_helper(n.left) + _size_helper(n.right)

# This function should return the total number of elements stored in a given BST.
#
# Params:
#   bst - the BST whose elements are to be counted
#
# Return:
#   Should return the total number of elements stored in bst.
def bst_size(bst):
    return _size_helper(bst.root)


# Helper: recursively compute height of a subtree rooted at node n.
# Returns -1 for an empty subtree (None node), per convention.
def _height_helper(n):
    if n is None:
        return -1
    left_h = _height_helper(n.left)
    right_h = _height_helper(n.right)
    return 1 + max(left_h, right_h)

# This function should return the height of a given BST, which is the maximum
# depth of any node in the tree (i.e. the number of edges in the path from
# the root to that node). Note that the height of an empty tree is -1 by
# convention.
#
# Params:
#   bst - the BST whose height is to be computed
#
# Return:
#   Should return the height of bst.
def bst_height(bst):
    return _height_helper(bst.root)


# Helper: recursively check whether any root-to-leaf path in the subtree
# rooted at n sums to `remaining` (i.e. we subtract each node's value as
# we descend, and check for 0 at a leaf).
def _path_sum_helper(n, remaining):
    if n is None:
        return False
    # Subtract this node's value from what we still need.
    remaining -= n.val
    # If this is a leaf, check whether the accumulated sum matches.
    if n.left is None and n.right is None:
        return remaining == 0
    # Otherwise recurse into whichever children exist.
    return _path_sum_helper(n.left, remaining) or _path_sum_helper(n.right, remaining)

# This function should determine whether a given BST contains a path from the
# root to a leaf in which the node values sum to a specified value.
#
# Params:
#   sum_value - the value to search for among the path sums of bst
#   bst       - the BST whose path sums to search
#
# Return:
#   Should return True if bst contains a path from the root to a leaf in which
#   the values of the nodes add up to sum_value. Should return False otherwise.
def bst_path_sum(sum_value, bst):
    return _path_sum_helper(bst.root, sum_value)


# ---------------------------------------------------------------------------
# In-order BST iterator
# ---------------------------------------------------------------------------
#
# Strategy: use an explicit stack (the provided Stack class) to simulate the
# recursive in-order traversal iteratively.
#
# Initialisation: push all left-spine nodes starting from the root onto the
# stack so the top of the stack always holds the next node to visit.
#
# has_next: True iff the stack is non-empty.
#
# next: pop the top node (that is the next in-order value), then push the
#       entire left spine of its right subtree so the invariant is restored.

class BSTIterator:

    def __init__(self, bst):
        self.stack = Stack()
        # Push all nodes along the leftmost path from the root.
        self._push_left_spine(bst.root)

    def _push_left_spine(self, node):
        """Push node and all of its left descendants onto the stack."""
        while node is not None:
            self.stack.push(node)
            node = node.left

    def has_next(self):
        return not self.stack.is_empty()

    def next(self):
        node = self.stack.pop()
        self._push_left_spine(node.right)
        return node.val


# This function should initialise a new in-order BST iterator given a
# specific BST over which to iterate.
#
# Params:
#   bst - the BST over which to perform in-order iteration. May not be None.
#
# Return:
#   Should return a new in-order BST iterator, initialised so that the first
#   value returned by next() is the first in-order value in bst (i.e. the
#   leftmost value in the tree).
def bst_iterator_create(bst):
    return BSTIterator(bst)


# This function should free all memory allocated to a BST iterator.
#
# Params:
#   iter_obj - the iterator whose memory is to be freed. May not be None.
def bst_iterator_free(iter_obj):
    # Pop everything off the stack so it is empty and can be garbage-collected.
    while not iter_obj.stack.is_empty():
        iter_obj.stack.pop()


# This function should return True if there is at least one more node to visit
# in the in-order iteration of the BST represented by a given iterator.
#
# Params:
#   iter_obj - the iterator to be checked for more values. May not be None.
def has_next(iter_obj):
    return iter_obj.has_next()


# This function should return the next value in the in-order iteration of the
# BST represented by a given iterator.
#
# Params:
#   iter_obj - the iterator whose next value is to be returned. May not be None
#              and must have at least one more value to be returned.
def next(iter_obj):
    return iter_obj.next()
