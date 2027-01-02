class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq = {}
        maxVal = 0
        for i in range(len(nums)):
            freq[nums[i]] = 1 + freq.get(nums[i], 0)

        for value in freq.values():
            if maxVal < value:
                maxVal = value
        
        for key, value in freq.items():
            if value == maxVal:
                return key