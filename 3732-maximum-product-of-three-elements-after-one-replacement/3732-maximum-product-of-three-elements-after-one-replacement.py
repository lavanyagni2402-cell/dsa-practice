class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx = 0
        mx2 = 0

        for x in nums:
            v = abs(x)

            if v > mx:
                mx2 = mx
                mx = v
            elif v > mx2:
                mx2 = v

        return mx * mx2 * 100000