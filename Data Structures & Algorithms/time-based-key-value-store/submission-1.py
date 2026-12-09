class TimeMap:

    def __init__(self):
        self.timestamps = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timestamps[key].append((timestamp, value))

    def _search(self, timestamp: int, values: list):
        left, right = 0, len(values)-1
        while left <= right:
            if left == right:
                return -1 if values[left][0] > timestamp else left
            middle = (left + right + 1)//2
            if values[middle][0] > timestamp:
                right = middle - 1
            else:
                left = middle
        return right

    def get(self, key: str, timestamp: int) -> str:
        values = self.timestamps[key]
        index = self._search(timestamp, values)
        return values[index][1] if index != -1 else ""
