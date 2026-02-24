# TREES:

'''A Tree is a non-linear hierarchical data structure made up of nodes connected by edges.

Unlike arrays or linked lists (linear), trees store data in a parent–child relationship.

Example structure:

        A
       / \
      B   C
     / \
    D   E'''

# IN-ORDER TRAVERSAL ==>   LEFT - ROOT - RIGHT
# PRE-ORDER TRAVERSAL ==>  ROOT - LEFT - RIGHT
# POST-ORDER TRAVERSAL ==> LEFT - RIGHT - ROOT

# write a code to demonstrate a binary search tree conversion into a inorder Traversal and print the Traversal path.
# TYPES OF TRAVERSALS.
# write a code to demonstrate a BINARY SEARCH TREE CONVERSION and DELETE THE LEAF.
 
 
    
# write a code to demonstrate a binary search tree conversion into a inorder Traversal 
# and print the Traversal path.
# IN-ORDER TRAVERSAL
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    else:
        root.left=insert(root.left,value)
    return root

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)
        
values=list(map(int,input("Enter Elements:").split()))
root=None 
for v in values:
    root=insert(root,v)
print(inorder(root))'''


# PRE-ORDER TRAVERSAL
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    else:
        root.left=insert(root.left,value)
    return root

def preorder(root):
    if root:
        print(root.data,end=" ")
        preorder(root.left)
        preorder(root.right)
        
values=list(map(int,input("Enter Elements:").split()))
root=None 
for v in values:
    root=insert(root,v)
print(preorder(root))'''


# POST-ORDER TRAVERSAL
'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    else:
        root.left=insert(root.left,value)
    return root

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data,end=" ")
        
values=list(map(int,input("Enter Elements:").split()))
root=None 
for v in values:
    root=insert(root,v)
print(postorder(root))'''


# write a code to demonstrate a BINARY SEARCH TREE CONVERSION and DELETE THE LEAF.

'''class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
        
def insert(root,val):
    if root is None:
        return node(val)
    if val<root.data:
        root.left=insert(root.left,val)
    else:
        root.right=insert(root.right,val)
    return root

def delete(root,val):
    if root is None:
        return None
    if val<root.data:
        root.left=delete(root.left,val)
    elif val>root.data:
        root.right=delete(root.right,val)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        temp=root.right 
        while temp.left:
            temp=temp.left 
        root.data=temp.data  
        root.right=delete(root.right,temp.data)
    return root
    
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)
        
values=list(map(int,input("Enter Elements:").split()))
root=None 
for v in values:
    root=insert(root,v)
print("BEFORE DELETE:")
inorder(root)
key=int(input("Enter Value to be Deleted:"))
root=delete(root,key)
print("After Delete:")
inorder(root)'''

import math
print(bin(10))
print(oct(255))
print(hex(255))
print(all([True,True,False]))
print(any([True,True,False]))
print(pow(2,3))
print(divmod(2,3))
print(math.sqrt(16))
print(math.factorial(2))
print(math.gcd(12,18))
print(math.lcm(12,18))
print(math.ceil(4.2))
print(math.floor(4.8))
print(round(4.8))
print(round(2.5))
print(round(3.5))# it will become even so it rounded of