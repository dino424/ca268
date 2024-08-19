class Node:
	def __init__(self, data):
		self.data = data
		self.next = None

	def find(self, e):
		current = self
		while (current != None):
			if current.data == e:
				return current
			current = current.next
		return None

head = Node("Dublin")
another_node = Node("Galway")
head.next = another_node
a_third_node = Node("Cork")
another_node.next = a_third_node

result = head.find("Galway")

print(result.data)
