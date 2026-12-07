class TimeMap:

    def __init__(self):
        self.store={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append([timestamp, value])
        return None

    def get(self, key: str, timestamp: int) -> str:
        ls = self.store.get(key,[])
        l = 0
        r = len(ls)-1
        res = ""
        while l<=r:
            mid = (l+r)//2
            if ls[mid][0]<=timestamp:
                res = ls[mid][1]
                l = mid+1
            else:
                r = mid-1
        return res





        
