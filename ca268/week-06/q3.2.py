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

	def reverse(self):
		l = []
		for val in self.items:
			l.append(val)
		x = self.size()
		i = 0
		while (i < x):
			self.dequeue()
			self.enqueue(l[i])
			i += 1
	def printq(self):
		for val in self.items:
			print(val)

	def reverse_k(self, k):
		l = []
		i = 0
		while i < k:
			l.appen

if __name__ == '__main__':
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    q.enqueue(4)
    q.enqueue(5)
    q.printq()
    print("\n")
    q.reverse()
    q.printq()
    print("\n")
    q.reverse_k(2)
    q.printq()
