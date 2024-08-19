
class TreeNode:
	def __init__(self, key):
		self.left = None
		self.right = None
		self.val = key

def insert(self, key):
	if root is None:
		return Treenode(key)
	if self.val < key:
		root.right = insert(root.right, key)
	else:
		root.left = insert(root.left, key)
	return root

def is_valid(root, min_val=float('-inf'), max_val=float('inf')):
	if root is None:
		return True
	if not min_val < root.val < max_val:
		return False
	return (is_valid(root.left, min_val, root.val) and is_valid(root.right, root.val, max_val))

def find_k(root, k):
	l = []
	def find(root):
		if root:
			find(root.left)
			l.append(root.val)
			find(root.right)
		return l[k - 1:k]
	return find(root)



root = TreeNode(2)
root.left = TreeNode(1)
root.right = TreeNode(3)
print(find_k(root, 1))
