class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        letter = False

        for i in range(len(s)):
            freq[s[i]] = 1 + freq.get(s[i], 0)

        for key, value in freq.items():
            if value == 1:
                letter = key
                break
        

        if letter != False:
            for i in range(len(s)):
                if letter == s[i]:
                    return i
        else:
            return -1