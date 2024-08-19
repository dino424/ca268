class TreeNode:
	def __init__(self, key):
		self.val = key
		self.left = None
		self.right = None

def heights(node):
	if node is None:
		return 0
	q = []
	q.append(node)
	height = 0
	while node is not None:
		node = node.left
		q.append(node)
	return len(q)


root = TreeNode(2)
root.left = TreeNode(1)
root.right = TreeNode(3)
root.right.right = TreeNode(4)
print(height(root))
