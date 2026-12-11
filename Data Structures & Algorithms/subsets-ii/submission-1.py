class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = set()
        subset = []

        def dfs(i):
            if i >= len(nums):
                res.add(tuple(subset))
                return
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()
            dfs(i + 1)

        nums.sort()
        dfs(0)
        return [list(x) for x in res]
