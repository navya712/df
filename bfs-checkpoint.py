class Node:
    def __init__(self,key):
        self.left=None
        self.right=None
        self.val=key
def printInorder(root):
        if root:
            printInorder(root.left)
            print(root.val,end="")
            printInorder(root.right)
def printPreorder(root):
        if root:
            print(root.val,end="")
            printPreorder(root.left)
            printPreorder(root.right)
def printPostorder(root):
        if root:
            printPostorder(root.left)
            printPostorder(root.right)
            print(root.val,end="")
if __name__=='__main__':
    root=Node(1)
    root.left=Node(5)
    root.right=Node(4)
    root.left.left=Node(5)
    root.left.right=Node(9)
print("\ninorder of binary tree is:")
printInorder(root)
print("\npreorder of binary tree is:")
printPreorder(root)
print("\npostorder of binary tree is:")
printPostorder(root)



        
        
