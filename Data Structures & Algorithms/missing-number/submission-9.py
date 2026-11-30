class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        count = 0
        nums.sort()

        for i in range(0, len(nums)):
            if nums[i] != count:
                return count
            
            count += 1
        
        return len(nums)