class TreeNode:
	def __init__(self, key):
		self.left = None
		self.right = None
		self.val = key


def inorder(root):
	inorder(root.left)
	print(root)
	inorder(root.right)
	
