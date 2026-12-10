class Solution:
    def arrayChange(self, nums, operations):
        mp = {}

        for i in range(len(nums)):
            mp[nums[i]] = i

        for old, new in operations:
            i = mp[old]
            nums[i] = new

            del mp[old]
            mp[new] = i

        return nums