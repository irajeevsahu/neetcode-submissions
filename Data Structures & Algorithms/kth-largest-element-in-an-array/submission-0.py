class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        ans = 0
        n=len(nums)
        while n >= k:
            ans = heapq.heappop(nums)
            n -= 1
        return ans
