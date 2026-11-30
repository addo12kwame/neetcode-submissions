from heapq import *
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        arr = stones
        heapify_max(stones)

        while len(arr) > 1:
            x = heappop_max(arr)
            y = heappop_max(arr)
            print(x,y)
            if x == y:
                continue
            y = x - y
            heappush_max(arr, y)
            # print(arr)


        
        return arr[0] if arr else 0

