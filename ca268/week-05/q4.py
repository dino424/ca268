class Node:
	def __init__(self, data):
		self.data = data
		self.next = None

head = Node(0)
current = head
for i in range(1, 5):
	x = i * 2
	new = Node(x)
	new.next = head
	head = new
current = head


def swap_pairs(head):
	dummy = Node(0)
	dummy.next = head
	current = dummy
	while current.next is not None and current.next.next is not None:
		first = current.next
		second = current.next.next
		first.next = second.next
		current.next = second
		current.next.next = first
		current = current.next.next
	return dummy.next

current = swap_pairs(current)

while current != None:
	print(current.data)
	current = current.next
