class Node:
	def __init__(self, data):
		self.data = data
		self.next = None

head = Node(0)
current = head
for i in range(1, 10):
	new = Node(i)
	new.next = head
	head = new
current = head
cur = head
while current != None:
	print(current.data)
	current = current.next

def rem(head, n):
	i = 0
	cur = head
	for i in range (i, n):
		print(cur)
		cur = cur.next

rem(cur, 4)
