# just throw every possible prefix of one array into a set

class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        prefixes = set()
        for n in arr1:
            n = str(n)
            for i in range(1, len(n) + 1):
                prefixes.add(n[0:i])
        
        size = 0
        for n in arr2:
            n = str(n)
            for i in range(1, len(n) + 1):
                if n[0:i] in prefixes:
                    size = max(size, i)
        
        return size
