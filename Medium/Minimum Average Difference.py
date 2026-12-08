class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        min_diff = float('inf')
        for i, prefix in enumerate(accumulate(nums), 1):
            right = (total - prefix) // (len(nums) - i or 1)
            diff = abs(prefix // i - right)
            if diff < min_diff:
                min_diff = min(min_diff, diff)
                result = i - 1
        return result
