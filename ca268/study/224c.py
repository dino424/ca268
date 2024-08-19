class Node:
	def __init__(self, item, left = None, right = None):
		self.item = item
		self.left = left
		self.right = right

class BST:
	def __init__(self, lst = None):
		self.root = None
		if lst != None:
			for x in lst:
				self.add(x)
	def recurse_add(self, ptr, item):
		if ptr == None
			return Node(item)
		elif item < ptr.item:
			ptr.left = self.recurse_add(ptr.left, item)
		elif item > ptr.item:
			ptr.right = self.recurse_add(ptr.right, item)
		return ptr
 	def add(self, item):
		self.root = self.recurse_add(self.root, item)
	def r_height(self, ptr):
		if ptr == None:
			return 0
		else:
			return 1 + max(self.r_height(ptr.left), self.r_height(ptr.right))
	def height(self): return self.r_height(self.root)

def balncechecker(root)
