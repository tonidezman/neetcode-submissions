class TwoSum:
    def __init__(self):
        self.arr = []

    def add(self, number: int) -> None:
        self.arr.append(number)
        
    def find(self, target: int) -> bool:
        self.arr.sort()
        l, r = 0, len(self.arr)-1
        while l < r:
            curr = self.arr[l] + self.arr[r]
            if curr == target:
                return True
            elif curr < target:
                l += 1
            else:
                r -= 1
        return False
