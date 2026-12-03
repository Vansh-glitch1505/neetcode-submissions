class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)
        res = r

        def timerate(rate):
            time = 1
            total = 0

            for w in weights:
                if total + w <= rate:
                    total += w
                else:
                    time += 1
                    total = w

            return time

        while l <= r:
            rate = (l + r) // 2

            time = timerate(rate)

            if time > days:
                l = rate + 1
            else:
                res = min(res, rate)
                r = rate - 1

        return res