class Queue:

	def __init__(self):
		self.items = []

	def is_empty(self):
		return self.items == []

	def enqueue(self, item):
		self.items.insert(0, item)

	def dequeue(self):
		return self.items.pop()

	def size(self):
		return len(self.items)

	def printq(self):
		for val in self.items:
			print(val)


def print_bin(n):
	my_q = Queue()
	my_q.enqueue("1")

	result = []

	for i in range(n):
		curr = my_q.dequeue()
		result.append(curr)

		my_q.enqueue(curr + "0")
		my_q.enqueue(curr + "1")

	return result
print(print_bin(16))
