class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)

        a = nums[0]
        b = nums[1]
        c = nums[n-2]
        d = nums[n-1]

        return max(a*b*100000, c*d*100000, -a*d*100000)