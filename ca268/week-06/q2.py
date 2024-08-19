#!/usr/bin/python3

class TreeNode(object):
	def __init__(self, key = 0):
		self.left = None
		self.right = None
		self.val = key


def is_valid(root, min_val=float('-inf'), max_val=float('-inf')):
	if root is None:
		return True
	if not min_val < root.val < max_val:
		return False
	else:
		return (is_vaild(root.left, min_val, root.val) and is_val(root.right, root.val,max_val)

root = TreeNode(2)
root.left = TreeNode(1)
root.right = TreeNode(3)

print(is_valid(root))

