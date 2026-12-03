"""BINARY SEARCH TREE
Theory: BST keeps smaller keys in the left subtree and larger keys in the
right. This ordering guides insert, search and delete.
Algorithm: recursively compare keys; deletion handles leaf, one-child and
two-child cases (replace two-child node with right-subtree minimum).
Inorder=Left-Root-Right; preorder=Root-Left-Right; postorder=Left-Right-Root.
Complexity: insert/search/delete O(h), recursion space O(h); balanced average
O(log n), skewed worst O(n). Each traversal O(n) time and O(h) stack space.
"""
class Node:
    def __init__(self,data): self.data=data; self.left=self.right=None

def insert(root,value):
    if root is None: return Node(value)
    if value<root.data: root.left=insert(root.left,value)
    elif value>root.data: root.right=insert(root.right,value)
    else: print("Duplicate value not allowed.")
    return root

def search(root,key):
    if root is None: return False
    if key==root.data: return True
    return search(root.left,key) if key<root.data else search(root.right,key)

def find_min(root):
    while root.left is not None: root=root.left
    return root

def delete(root,key):
    if root is None: return None
    if key<root.data: root.left=delete(root.left,key)
    elif key>root.data: root.right=delete(root.right,key)
    elif root.left is None and root.right is None: return None
    elif root.left is None: return root.right
    elif root.right is None: return root.left
    else:
        successor=find_min(root.right); root.data=successor.data
        root.right=delete(root.right,successor.data)
    return root

def inorder(root):
    if root: inorder(root.left); print(root.data,end=" "); inorder(root.right)
def preorder(root):
    if root: print(root.data,end=" "); preorder(root.left); preorder(root.right)
def postorder(root):
    if root: postorder(root.left); postorder(root.right); print(root.data,end=" ")

if __name__=="__main__":
    root=None
    while True:
        print("\n--- BINARY SEARCH TREE MENU ---\n1. Insert\n2. Delete\n3. Search\n4. Inorder Traversal\n5. Preorder Traversal\n6. Postorder Traversal\n7. Exit")
        c=input("Enter your choice: ")
        if c=="1": root=insert(root,int(input("Enter value to insert: ")))
        elif c=="2":
            v=int(input("Enter value to delete: "))
            if search(root,v): root=delete(root,v); print(v,"deleted successfully.")
            else: print("Value not found.")
        elif c=="3":
            v=int(input("Enter value to search: ")); print("Found in BST." if search(root,v) else "Not found in BST.")
        elif c in ("4","5","6"):
            if root is None: print("BST is empty.")
            else:
                print("Traversal:",end=" "); {"4":inorder,"5":preorder,"6":postorder}[c](root); print()
        elif c=="7": print("Program terminated."); break
        else: print("Invalid choice. Please try again.")
