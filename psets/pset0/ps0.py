#################
#               #
# Problem Set 0 #
#               #
#################


#
# Setup
#
class BinaryTree:
    def __init__(self, root):
        """
        :param root: the root of the binary tree
        """
        self.root: BTvertex = root
 
class BTvertex:
    def __init__(self, key):
        """
        :param: the key associated with the vertex of the binary tree
        """
        self.parent: BTvertex = None
        self.left: BTvertex = None
        self.right: BTvertex = None
        self.key: int = key
        self.size: int = None


#
# Problem 1a
#

# Input: BTvertex v, the root of a BinaryTree of size n
# Output: Up to you
# Side effect: sets the size of each vertex n in the
# ... tree rooted at vertex v to the size of that subtree
# Runtime: O(n)
def calculate_sizes(v):

    # Take care of tree edges
    if v is None:
        pass

    # Set leaf size to 1
    if not v.left and not v.right:
        v.size = 1
        return 1

    # Node with 1 child
    elif not v.left and v.right:
        v.size = 1 + calculate_sizes(v.right)

    elif v.left and not v.right:
        v.size = 1 + calculate_sizes(v.left)

    # Node with 2 children
    else:
        v.size = 1 + calculate_sizes(v.right) + calculate_sizes(v.left)

    return v.size


#
# Problem 1c
#

# Input: a positive integer t, 
# ...BTvertex v, the root of a BinaryTree of size n >= 2t+1
# Output: BTvertex, descendent of v such that its size is between 
# ... t and 2t-1 (inclusive)
# Runtime: O(h) 

def FindDescendantOfSize(t, v):

    # Set size bound
    upper = 2*t-1

    # Define size function that returns 0 if node is None
    def return_size(node):
        if node is None:
            return 0
        return node.size

    # Current vertex
    w = v

    # Find vertex at the boundary size
    while w.size > upper:

        # Move to the larger subtree
        if return_size(w.left) > return_size(w.right):
            next = w.left
        else:
            next = w.right
        w = next

    return w