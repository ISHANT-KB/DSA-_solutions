class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seen:
                return [seen[complement], i]
            seen[nums[i]] = i



object = Solution()
print(object.twoSum([2, 7, 11, 15], 9))# Output: [0, 1]
