
# iterate through each possible center position (either on a character or between characters)
# then iterate through substr size/radius
# O(n^2). The true brute force where you check every possible substr and don't early break would be O(n^3)

from math import floor, ceil

class Solution:
    def longestPalindrome(self, s: str) -> str:
        if(len(s) == 0):
            return 0

        longest = []
        
        for i in range(0, len(s) * 2): # can't iterate by 0.5 in python so double then divide by 2
            center = i / 2
            for radius in range(0, len(s)):
                left = floor(center - radius)
                right = ceil(center + radius)
                if left < 0 or right >= len(s):
                    break
                if s[left] != s[right]:
                    break
                if right - left + 1 > len(longest):
                    longest = s[left : right + 1]
                    
        return longest