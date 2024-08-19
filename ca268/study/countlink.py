class Node:
 	def __init__(self, item, next):
 		self.item = item
 		self.next = next
class LinkedLList:
 	def __init__(self):
 		self.head = None
 	def add(self, item):
 		self.head = Node(item, self.head)
 	def remove(self):
 		if self.is_empty():
 			return None
 		else:
 			item = self.head.item
 			self.head = self.head.next # remove the item by moving the head pointer
	 	return item
 	def is_empty(self):
 		return self.head == None
 	def countnodes(self):
 		if self.is_empty():
 			return 0
 		def counter(node):
 			if node is None:
 				return 0
 			return 1 + counter(node.next)
 		return counter(self.head)

linked_list = LinkedLList()

linked_list.add(3)
linked_list.add(7)
linked_list.add(1)
print("Number of nodes:", linked_list.countnodes())
