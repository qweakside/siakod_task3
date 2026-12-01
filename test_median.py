import random
import unittest
from binaryheap import BinaryHeap
from mediantracker import MedianTracker, NaiveMedianTracker


def assert_heap_invariant(test_case: unittest.TestCase, heap: BinaryHeap) -> None:
    """Проверяет, что каждый родитель приоритетнее своих детей."""
    n = heap.size()
    for i in range(n):
        left = 2 * i + 1
        right = 2 * i + 2
        if left < n:
            test_case.assertFalse(heap.compare(heap.heap[left], heap.heap[i]))
        if right < n:
            test_case.assertFalse(heap.compare(heap.heap[right], heap.heap[i]))


def assert_tracker_invariant(test_case: unittest.TestCase, tracker: MedianTracker) -> None:
    """Проверяет свойства обеих куч, разницу размеров и порядок половин."""
    assert_heap_invariant(test_case, tracker.max_heap)
    assert_heap_invariant(test_case, tracker.min_heap)

    test_case.assertLessEqual(abs(tracker.max_heap.size() - tracker.min_heap.size()), 1)

    if tracker.max_heap.size() > 0 and tracker.min_heap.size() > 0:
        test_case.assertLessEqual(tracker.max_heap.peek(), tracker.min_heap.peek())


class TestHeapAndMedian(unittest.TestCase):
    def test_heap_negative_and_operations(self):
        for heap_name in ('Max', 'Min'):
            is_max = (heap_name == 'Max')
            heap = BinaryHeap(heap_name)
            nums = [-15, 0, -3, -42, 10, -3, 7]
            for x in nums:
                heap.push(x)
                assert_heap_invariant(self, heap)

            new_val = -100 if is_max else 100
            replaced = heap.replace_top(new_val)
            assert_heap_invariant(self, heap)

            expected = list(nums)
            expected.remove(replaced)
            expected.append(new_val)
            expected.sort(reverse=is_max)

            extracted = []
            while heap.size() > 0:
                extracted.append(heap.pop())
                assert_heap_invariant(self, heap)

            self.assertEqual(extracted, expected)

    def test_heapify(self):
        items = [-5, 12, 0, -20, 8, 3, -1]
        for heap_name in ('Max', 'Min'):
            is_max = (heap_name == 'Max')
            heap = BinaryHeap(heap_name)
            heap.heapify(items)
            assert_heap_invariant(self, heap)
            self.assertEqual(heap.peek(), max(items) if is_max else min(items))

    def test_empty_and_single(self):
        tracker = MedianTracker()
        self.assertIsNone(tracker.get_median())
        tracker.add(42)
        assert_tracker_invariant(self, tracker)
        self.assertEqual(tracker.get_median(), 42)

    def test_sequences_against_baseline(self):
        rng = random.Random(123)
        cases = {
            "zeros": [0, 0, 0, 0, 0],
            "duplicates": [7, 7, 2, 2, 7, 2, 7],
            "ascending": list(range(1, 30)),
            "descending": list(range(30, 0, -1)),
            "random": [rng.randint(0, 200) for _ in range(100)],
        }
        for name, seq in cases.items():
            with self.subTest(case=name):
                fast = MedianTracker()
                slow = NaiveMedianTracker()
                for x in seq:
                    fast.add(x)
                    slow.add(x)
                    assert_tracker_invariant(self, fast)
                    self.assertEqual(fast.get_median(), slow.get_median())


if __name__ == "__main__":
    unittest.main()