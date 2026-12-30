class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        res = [nums[0]]

        for i in range(1, len(nums)):
            if nums[i] != nums[i-1]:
                res.append(nums[i])

        nums[:] = res
        return len(res)