class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        l = 0
        r = len(people) - 1
        people.sort()
        count = 0

        while l <= r:
            remain = limit - people[r]
            count += 1
            r -= 1
            if l <= r and remain >= people[l]:
                l +=1
        
        return count