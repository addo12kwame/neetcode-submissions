from heapq import *
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        arr = [-s for s in nums]
        heapify(arr)
        ans = 0
        for _ in range(k):
            ans = heappop(arr)
        return -ans