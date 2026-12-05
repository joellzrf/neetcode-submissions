class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pos = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in pos:
                return [pos[diff], i]
            pos[nums[i]] = i
        return []