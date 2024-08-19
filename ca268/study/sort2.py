class Node:
	def __init__(self, data):
		self.data = data
		self.next = None

class List:
	def __init__(self):
		self.head = None

	def append(self, new):
		new_node = Node(new)

		if self.head is None:
			self.head = new_node
			return
		current = self.head
		new_node.next = current
		self.head = new_node

	def sortedMerge(self, a,b):
		result = None
		if a is None:
			return b
		if b is None:
		 	return a
		if a.data <= b.data:
			result = a
			result.next = self.sortedMerge(a.next, b)

		else:
			result = b
			result.next = self.sortedMerge(b.next, a)

		return result

	def mergeSort(self, h):
		if h is None or h.next is None:
			return h

		middle = self.get_mid(h)
		aftermiddle = middle.next

		middle.next = None

		left = self.mergeSort(h)
		right = self.mergeSort(aftermiddle)

		result = self.sortedMerge(left, right)

		return result

	def get_mid(self, h):
		if h is None and h.next is None:
			return h

		fast = h
		slow = h

		while( fast.next is not None and fast.next.next is not None):
			slow = slow.next
			fast = fast.next.next

		return slow

def printlist(head):
        if head is None:
        	print("")
        else:
        	current = head

        	while current:
        			print(current.data)
        			current = current.next

li = List()
li.append(15)
li.append(10)
li.append(5)
li.append(20)
li.append(3)
li.append(2)
printlist(li.head)
li.head = li.mergeSort(li.head)
printlist(li.head)
