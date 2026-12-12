class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        numb = 0
        numset = set(nums)

        for num in nums:
            if numb in numset:
                numb += 1
            else:
                return numb
        
        return numb