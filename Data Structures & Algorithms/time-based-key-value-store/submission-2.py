class TimeMap:

    def __init__(self):
        self.seen = {}


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.seen:
            self.seen[key].append([value, timestamp])
        else:
            self.seen[key] = [[value, timestamp]]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.seen:
            return ""
        ret = ""
        lst = self.seen[key]
        l = 0
        r = len(lst) - 1
        while l <= r:
            mid = (l + r) // 2
            if lst[mid][1] <= timestamp:
                ret = lst[mid][0]
                l = mid + 1
            else:
                r = mid - 1
        return ret
        
