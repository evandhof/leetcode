# easy. Keep track of all 4 bounds, outer loop while true, iterate top line, 
# then right, then bottom, then left. Check conditions for break before each
# inner loop

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        c_start = 0
        c_stop = len(matrix[0])
        r_start = 0
        r_stop = len(matrix)

        res = []
        while True:
            if c_start >= c_stop:
                break
            for c in range(c_start, c_stop):
                res.append(matrix[r_start][c])
            r_start += 1
            
            if r_start >= r_stop:
                break
            for r in range(r_start, r_stop):
                res.append(matrix[r][c_stop - 1])
            c_stop -= 1
            
            if c_start >= c_stop:
                break
            for c in range(c_stop - 1, c_start - 1, -1):
                res.append(matrix[r_stop - 1][c])
            r_stop -= 1
            
            if r_start >= r_stop:
                break
            for r in range(r_stop - 1, r_start - 1, -1):
                res.append(matrix[r][c_start])
            c_start += 1
        
        return res


