# Easy. keep a running count of adjacent pairs. For each update, check how many
# pairs it is adding or removing, then update the running count. No need to
# ever iterate over the colors array. 
#
# careful not to count adjacent 0s as matching
#
# to minimize LoC and conditional bound checking, just have a helper function 
# that returns 1 if indexes are in bounds, matching colors, and nonzero (0 otherwise)
# then accumulate using the helper

def valid_and_same(i, j, colors):
    if i >= 0 and j < len(colors) and colors[i] == colors[j] and colors[i] != 0:
        return 1
    return 0


class Solution:
    def colorTheArray(self, n: int, queries: List[List[int]]) -> List[int]:
        colors = [0] * n

        adj_pairs = 0
        res = []

        for i, c in queries:
            prev = valid_and_same(i - 1, i, colors) + valid_and_same(i, i + 1, colors)
            colors[i] = c
            new = valid_and_same(i - 1, i, colors) + valid_and_same(i, i + 1, colors)
            change = new - prev
            adj_pairs += change
            res.append(adj_pairs)
        
        return res
