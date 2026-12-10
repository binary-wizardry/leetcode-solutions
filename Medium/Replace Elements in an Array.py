class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        indexes = {num: i for i, num in enumerate(nums)}
        for old, new in operations:
            index = indexes.pop(old)
            nums[index] = new
            indexes[new] = index
        return nums
