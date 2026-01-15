# The logic for figuring out which changes to make is actually kind of complex, but there's 
# few options so you can just try all of them 

# you can integer math in python with x // y 

# you could also just sum the y_counts to get y size instead of figuring out the math

# could do the combinatorial as follows for fewer characters:
# for i in (0, 1, 2)
#   for j in (0, 1, 2)
#       if i == j:
#           continue
#       ...

class Solution:
    def minimumOperationsToWriteY(self, grid: List[List[int]]) -> int:
        
        y_counts = [0] * 3
        off_counts = [0] * 3

        def in_y(r, c):
            if r > len(grid) / 2:
                return c == floor(len(grid) / 2)
            
            if c < len(grid) / 2:
                return r == c
            
            return c == len(grid) - 1 - r

        for r in range(len(grid)):
            for c in range(len(grid)):
                if in_y(r, c):
                    y_counts[grid[r][c]] += 1
                else:
                    off_counts[grid[r][c]] += 1
        
        max_i = 0
        for i in [1, 2]:
            if off_counts[i] > off_counts[max_i]:
                max_i = i
        max_off = off_counts[max_i]
        
        # if max occurs multiple times, don't worr yabout setting y different
        if sum([1 for a in off_counts if a == off_counts[max_i]]) > 1:
            max_i = -1
        
        max_y = -1
        for i in range(3):
            if i == max_i:
                continue
            
            if y_counts[i] > max_y:
                max_y = y_counts[i]
                
        y_size = len(grid) + floor(len(grid) / 2)
        off_size = len(grid) * len(grid) - y_size

        op1 = (off_size - off_counts[0]) + (y_size - max(y_counts[1], y_counts[2]))
        op2 = (off_size - off_counts[1]) + (y_size - max(y_counts[0], y_counts[2]))
        op3 = (off_size - off_counts[2]) + (y_size - max(y_counts[0], y_counts[1]))

        return min(op1, op2, op3)
