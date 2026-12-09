class MedianFinder:
    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        self.nums.append(num)

    def findMedian(self) -> float:
        n = len(self.nums)
        nums = sorted(self.nums)
        if n % 2 == 1:
            return nums[n // 2]
        return (nums[n // 2] + nums[n // 2 - 1]) / 2
