class Node:
	def __init__(self, data):
		self.data = data
		self.next = None

def rev(n):
	if n.next is None or n is None:
		return n
	rest = rev(n.next)

	n.next.next = n
	n.next = None
