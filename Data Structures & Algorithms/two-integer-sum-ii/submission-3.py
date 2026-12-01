class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}
        res = []

        for i in range(len(numbers)):
            diff = target - numbers[i]

            if diff in seen:
                res.extend([seen[diff], i+1])
                return res
            else:
                seen[numbers[i]] = i + 1

        return res