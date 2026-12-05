class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pos = {}
        
        for i in range(len(nums)):
            current_target = target - nums[i]
            if current_target in pos.keys():
                return [pos[current_target], i]
            pos[nums[i]] = i
            
        return []