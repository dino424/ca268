class Tree:
	def __init__(self, data):
		self.left = None
		self.right = None
		self.data = data


T = Tree(14)
T.left = Tree(2)
T.left.left = Tree(1)
T.left.right = Tree(3)

T.right = Tree(11)
T.right.left = Tree(10)
T.right.right = Tree(30)

T.right.left.left = Tree(7)
T.right.right.left = Tree(40)

def inorder(node):
	if node:
		inorder(node.left)

		print(node.data)

		inorder(node.right)
