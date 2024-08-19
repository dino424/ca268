class TreeNode:
	def __init__(self, key):
		self.left = None
		self.right = None
		self.val = key

def insert(root, key):
	if root is None:
		return TreeNode(key)
	else:
		if root.val < key:
			root.right = insert(root.right, key)
		else:
			root.left = insert(root.left, key)
		return root

root = TreeNode(10)
root = insert(root, 5)
root = insert(root, 15)
