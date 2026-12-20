
class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        ans = 0

        for i in range(len(nums)):
            mini = maxi = nums[i]

            for j in range(i + 1, len(nums)):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])
                ans += maxi - mini

        return ans
