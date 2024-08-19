class Node:
	def __init__(self, data):
		self.data = data
		self.next = None

head = Node(0)
c = head
for i in range(1, 51):
	x = i * 2
	new = Node(x)
	new.next = head

	head = new
c = head
while c != None:
	print(c.data)
	c = c.next
