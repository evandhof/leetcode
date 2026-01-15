# easy but the numbers aren't indexes, they're arbitrary. Use a dict instead of 
# an adjacency matrix array

class Solution:
    def restoreArray(self, adjacentPairs: List[List[int]]) -> List[int]:
        adj_dict = {}

        for u, v in adjacentPairs:
            if u not in adj_dict:
                adj_dict[u] = []
            if v not in adj_dict:
                adj_dict[v] = []

            adj_dict[u].append(v)
            adj_dict[v].append(u)
        
        res = []
        curr = None
        # find one of the ends to start at 
        for u, adjacents in adj_dict.items():
            if len(adjacents) == 1:
                curr = u
                break
        
        while curr is not None:
            prev = None
            if len(res) != 0:
                prev = res[-1]

            res.append(curr)
            if len(adj_dict[curr]) == 1:
                if len(res) != 1:
                    curr = None
                else:
                    curr = adj_dict[curr][0]
            elif adj_dict[curr][0] != prev:
                curr = adj_dict[curr][0]
            else:
                curr = adj_dict[curr][1]
        
        return res
            


