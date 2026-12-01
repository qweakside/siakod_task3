from binaryheap import BinaryHeap


class MedianTracker:
    def __init__(self):
        self.max_heap = BinaryHeap('Max')
        self.min_heap = BinaryHeap('Min')

    def add_num(self, x):
        if self.max_heap.size() == 0 or x <= self.max_heap.peek():
            self.max_heap.push(x)
        else:
            self.min_heap.push(x)
        if self.max_heap.size() > self.min_heap.size() + 1:
            self.min_heap.push(self.max_heap.pop())
        elif self.min_heap.size() > self.max_heap.size() + 1:
            self.max_heap.push(self.min_heap.pop())

    def get_median(self):
        if self.max_heap.size() == 0 and self.min_heap.size() == 0:
            return None

        if self.max_heap.size() > self.min_heap.size():
            return self.max_heap.peek()
        if self.min_heap.size() > self.max_heap.size():
            return self.min_heap.peek()

        return (self.max_heap.peek() + self.min_heap.peek()) / 2

class NaiveMedianTracker:
    def __init__(self):
        self.values = []

    def add(self, value) -> None:
        self.values.append(value)
        self.values.sort()

    def get_median(self):
        n = len(self.values)
        if n == 0:
            return None
        mid = n // 2
        if n % 2 == 1:
            return self.values[mid]
        return (self.values[mid - 1] + self.values[mid]) / 2