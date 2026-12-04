class Solution:
    def enough(self, rate):
        return sum(math.ceil(count/rate) for count in self.piles) <= self.h
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        self.piles = piles
        self.h = h
        left, right = 1, max(piles)
        while left + 1 < right:
            middle = (left+right)//2
            if self.enough(middle):
                right = middle
            else:
                left = middle + 1
        if self.enough(left):
            return left
        return right