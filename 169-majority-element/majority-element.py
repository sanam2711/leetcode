class Solution(object):
    def majorityElement(self, nums):
        count = 0
        current = None

        for i in range(len(nums)):
            if count == 0:
                current = nums[i]

            if nums[i] == current:
                count += 1
            else:
                count -= 1

        return current