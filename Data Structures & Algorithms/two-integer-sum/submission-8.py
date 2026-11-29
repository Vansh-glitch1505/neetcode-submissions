class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, n in enumerate(nums):
            numb = target - n
            if numb in seen:
                return([seen[numb], i])
            seen[n] = i
        
        return -1