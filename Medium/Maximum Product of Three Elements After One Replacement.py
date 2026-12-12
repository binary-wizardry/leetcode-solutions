class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx1 = mx2 = 0
        for num in nums:
            if abs(num) > mx1:
                mx1, mx2 = abs(num), mx1
            elif abs(num) > mx2:
                mx2 = abs(num)
        return mx1 * mx2 * 10 ** 5
