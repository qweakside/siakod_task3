import json
from mediantracker import MedianTracker


def process_file(filepath: str) -> None:
    tracker = MedianTracker()
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            latency = json.loads(line)
            tracker.add(latency)
            print(json.dumps(tracker.get_median()))


if __name__ == "__main__":
    process_file("input.jsonl")