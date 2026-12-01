import random
import statistics
import time
import tracemalloc
from mediantracker import MedianTracker, NaiveMedianTracker


def run_once(tracker_cls, data):
    tracker = tracker_cls()
    checksum = 0.0
    for x in data:
        tracker.add(x)
        checksum += tracker.get_median()
    return checksum


def measure_time_ns(tracker_cls, data, repeats=7):
    # Прогрев
    run_once(tracker_cls, data)

    times = []
    sink = 0.0
    for _ in range(repeats):
        start = time.perf_counter_ns()
        sink += run_once(tracker_cls, data)
        end = time.perf_counter_ns()
        times.append(end - start)
    return int(statistics.median(times)), sink


def measure_peak_memory(tracker_cls, data):
    tracemalloc.start()
    _ = run_once(tracker_cls, data)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


if __name__ == "__main__":
    rng = random.Random(42)
    sizes = [250, 500, 1000, 2000, 4000, 8000]
    total_sink = 0.0

    print(f"{'N':>6} | {'Heap (ms)':>10} | {'Sort (ms)':>10} | {'Heap mem (KB)':>13} | {'Sort mem (KB)':>13}")
    print("-" * 64)

    for n in sizes:
        data = [rng.randint(0, 10000) for _ in range(n)]
        t_heap, s1 = measure_time_ns(MedianTracker, data)
        t_sort, s2 = measure_time_ns(NaiveMedianTracker, data)
        m_heap = measure_peak_memory(MedianTracker, data)
        m_sort = measure_peak_memory(NaiveMedianTracker, data)
        total_sink += s1 + s2

        print(f"{n:>6} | {t_heap / 1e6:>10.2f} | {t_sort / 1e6:>10.2f} | {m_heap / 1024:>13.1f} | {m_sort / 1024:>13.1f}")

    print(f"\nКонтрольная сумма: {total_sink:.1f}")