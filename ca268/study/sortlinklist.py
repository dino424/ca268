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

	def sortedMerge(self, a, b):
		result = None

		if a == None:
			return b
		if b == None:
			return a
		if a.data <= b.data:
			result = a
			result.next = self.sortedMerge(a.next, b)
		else:
			result = b
			result.next = self.sortedMerge(a, b.next)
		return result

	def mergeSort(self, h):
		if h == None or h.next == None:
			return h

		middle = self.getMiddle(h)
		nexttomiddle = middle.next

		middle.next = None

		left = self.mergeSort(h)

		right = self.mergeSort(nexttomiddle)

		sortedlist = self.sortedMerge(left, right)
		return sortedlist

	def getMiddle(self, head):
		if head == None:
			return head

		slow = head
		fast = head

		while (fast.nxt != None and fast.next.next != None):
			slow = slow.next
			fast = fast.next.next

		return slow


