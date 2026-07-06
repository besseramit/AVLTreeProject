# id1: 331774554
# name1: Ohad Gal Elbaz
# username1: ohadgalelbaz
# id2: 209937085
# name2: Amit Besser
# username2: amitbesser


"""A class representing a node in an AVL tree"""


class AVLNode(object):
    """Constructor, you are allowed to add more fields.

    @type key: int
    @param key: key of your node
    @type value: string
    @param value: data of your node
    """

    def __init__(self, key, value):
        self.key = key
        self.value = value

        if key is not None: #Virtual Node
            self.left = AVLNode(None, None)
            self.right = AVLNode(None, None)
            self.height = 0
        else: 
            self.left = None
            self.right = None
            self.height = -1
        self.parent = None

    """returns whether self is not a virtual node 

    @rtype: bool
    @returns: False if self is a virtual node, True otherwise.
    """

    def is_real_node(self):
        return self.key is not None
    
    def compute_bf(self):
        return self.left.height - self.right.height

"""
A class implementing an AVL tree.
"""


class AVLTree(object):

    """
    Constructor, you are allowed to add more fields.

    @type is_avl: boolean
    @param is_avl: If True then tree is AVL, otherwise it is just a "regular" binary search tree, without rotations.
    """

    def __init__(self, is_avl):
        self.root = None
        self.is_avl = is_avl
        self._size = 0

    """searches for a node in the dictionary corresponding to the key (starting at the root)

    @type key: int
    @param key: a key to be searched
    @rtype: (AVLNode,int)
    @returns: a tuple (x, search_time) where x is the node corresponding to key (or None if not found)
    and search_time is the search time, as defined and explained in the assignment.
    """

    def search(self, key):
        node = self.root
        search_time = 0
        
        while node is not None and node.is_real_node():
            search_time += 1
            if node.key > key:
                node = node.left
            elif node.key < key:
                node = node.right
            else: 
                return node, search_time
                
        return None, search_time + 1


    """inserts a new node into the dictionary with corresponding key and value (starting at the root)

    @type key: int
    @pre: key currently does not appear in the dictionary
    @param key: key of item that is to be inserted to self
    @type val: string
    @param val: the value of the item
    @rtype: (AVLNode,int,int,int)
    @returns: a 4-tuple (x, search_time, rotations, height_changes), where x is the new node
    and the other 3 return values are as defined and explained in the assignment.
    """
    def insert(self, key, val):
        search_time = 0
        rotations = 0
        height_changes = 0

        self._size += 1

        # empty tree
        if self.root is None or not self.root.is_real_node():
            self.root = AVLNode(key, val)
            return self.root, search_time, rotations, height_changes

        # BST insert
        node = self.root
        while True:
            search_time += 1
            if key < node.key:
                if not node.left.is_real_node():
                    search_time += 1
                    break
                node = node.left
            else:
                if not node.right.is_real_node():
                    search_time += 1
                    break
                node = node.right

        new_node = AVLNode(key, val)
        new_node.parent = node
        
        if key < node.key:
            node.left = new_node
        else:
            node.right = new_node

        # AVL
        y = node
        while y is not None and y.is_real_node():
            
            if self.is_avl:
                bf = y.compute_bf()

                if bf > 1 or bf < -1:
                    parent_of_y = y.parent 

                    if bf > 1:
                        if y.left.compute_bf() >= 0: # LL
                            new_sub_root = self.right_rotation(y)
                            rotations += 1
                        else: # LR
                            y.left = self.left_rotation(y.left) 
                            new_sub_root = self.right_rotation(y)
                            rotations += 2
                    else:
                        if y.right.compute_bf() <= 0: # RR
                            new_sub_root = self.left_rotation(y)
                            rotations += 1
                        else: # RL
                            y.right = self.right_rotation(y.right)
                            new_sub_root = self.left_rotation(y)
                            rotations += 2

                    if parent_of_y is None:
                        self.root = new_sub_root
                    elif parent_of_y.left == y:
                        parent_of_y.left = new_sub_root
                    else:
                        parent_of_y.right = new_sub_root

                    break

            old_height = y.height
            new_height = 1 + max(y.left.height, y.right.height)
            
            if new_height != old_height:
                y.height = new_height
                height_changes += 1
                y = y.parent
            else:
                break

        return new_node, search_time, rotations, height_changes



    """deletes node from the dictionary

    @type node: AVLNode
    @pre: node is a real pointer to a node in self
    """

    def delete(self, node):
        
        if node.left.is_real_node() and node.right.is_real_node():
            removed_parent = self.inorderSuccessor(node).parent
            if removed_parent is node:
                removed_parent = self.inorderSuccessor(node)
        else:
            removed_parent = node.parent
 
        self.bst_delete(node)
        self._size -= 1
 
        if not self.is_avl:
            return
 
        y = removed_parent
        while y is not None and y.is_real_node():
            y.height = 1 + max(y.left.height, y.right.height)
 
            bf = y.compute_bf()
 
            if bf > 1 or bf < -1:
                parent_of_y = y.parent
 
                if bf > 1:
                    if y.left.compute_bf() >= 0: # LL
                        new_sub_root = self.right_rotation(y)
                    else: # LR
                        y.left = self.left_rotation(y.left)
                        new_sub_root = self.right_rotation(y)
                else:
                    if y.right.compute_bf() <= 0: # RR
                        new_sub_root = self.left_rotation(y)
                    else: # RL
                        y.right = self.right_rotation(y.right)
                        new_sub_root = self.left_rotation(y)
 
                if parent_of_y is None:
                    self.root = new_sub_root
                elif parent_of_y.left == y:
                    parent_of_y.left = new_sub_root
                else:
                    parent_of_y.right = new_sub_root
 
                y = new_sub_root
 
            y = y.parent

    """implements deletion from a BST
    @type node: BST node
    """
    def bst_delete(self, node):
        left = node.left
        right = node.right
        parent = node.parent

        side = None
        if parent is not None:
            side = 1 if node is parent.right else -1

        has_left = left is not None and left.is_real_node()
        has_right = right is not None and right.is_real_node()
        
        if has_left and has_right:
            successor = self.inorderSuccessor(node)
            succ_parent = successor.parent
            succ_right = successor.right  

            if succ_parent is not node:

                succ_parent.left = succ_right
                if succ_right is not None:
                    succ_right.parent = succ_parent

                successor.right = right
                right.parent = successor
                
            successor.left = left
            left.parent = successor

            successor.parent = parent
            if parent is None:
                self.root = successor
            elif side == 1:
                parent.right = successor
            else:
                parent.left = successor
            return

        if has_left or has_right:
            child = left if has_left else right
            child.parent = parent
            if parent is None:
                self.root = child
            elif side == 1:
                parent.right = child
            else:
                parent.left = child
            return


        if parent is None:
            self.root = None
        elif side == 1:
            parent.right = AVLNode(None, None)
            parent.right.parent = parent
        else:
            parent.left = AVLNode(None, None) 
            parent.left.parent = parent
        return

    """returns a list representing dictionary 

    @rtype: list
    @returns: a list of (key, value) tuples sorted by key, representing the data structure
    """

    def avl_to_list(self):
        res = []
        self.avl_to_list_rec(self.root, res)
        return res

    def avl_to_list_rec(self, node, lst):
        if node is None or not node.is_real_node():
            return
        self.avl_to_list_rec(node.left, lst)
        lst.append((node.key, node.value))
        self.avl_to_list_rec(node.right, lst)


    """returns the number of items in dictionary 

    @rtype: int
    @returns: the number of items in dictionary 
    """

    def size(self):
        return self._size

    """returns the root of the tree representing the dictionary

    @rtype: AVLNode
    @returns: the root, None if the dictionary is empty
    """

    def get_root(self):
        return self.root

    """returns the height of the tree

        @rtype: int
        @returns: the height of the tree 
        """

    def get_height(self):
        if self.root is None:
            return -1
        return self.root.height
    

    def right_rotation(self, node):
        y = node.left
        z = y.right
        
        y.right = node
        node.left = z

        y.parent = node.parent
        node.parent = y
        if z.is_real_node():
            z.parent = node

        node.height = 1 + max(node.right.height, node.left.height)
        y.height = 1 + max(y.right.height, y.left.height)

        return y

    def left_rotation(self, node):
        y = node.right
        z = y.left
        
        y.left = node
        node.right = z

        y.parent = node.parent
        node.parent = y
        if z.is_real_node():
            z.parent = node

        node.height = 1 + max(node.right.height, node.left.height)
        y.height = 1 + max(y.right.height, y.left.height)

        return y
        
    def inorderSuccessor(self, node):
        if node is None or not node.is_real_node():
            return None

        if node.right is not None and node.right.is_real_node():
            node = node.right
            while node.left is not None and node.left.is_real_node():
                node = node.left
            return node

        parent = node.parent
        while parent is not None and node is parent.right:
            node = parent
            parent = parent.parent
        return parent

    def inorderPredecessor(self, node):
        if node is None or not node.is_real_node():
            return None

        if node.left is not None and node.left.is_real_node():
            node = node.left
            while node.right is not None and node.right.is_real_node():
                node = node.right
            return node
            
        parent = node.parent
        while parent is not None and node is parent.left:
            node = parent
            parent = parent.parent
        return parent


