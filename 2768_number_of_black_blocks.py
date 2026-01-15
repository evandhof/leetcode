# kind of hard. The solution isn't that theoretically difficult, but tricky to write out

# Build a set of the black squares (need to collapse to 1D indexes), then iterate black
# squares and check the blocks that they're a part of for their total black square count
# and increment tallies. This will double count blocks with 2 black squares, triple 3 squares 
# and quadruple 4 squares, so divide the final tallies by their respective square count.
# The remaining blocks have 0 black squares -- total blocks is (m - 1) * (n - 1)

# JK apparently you can use tuples as dict/set keys in python I'm just tripping -- it's 
# a problem in c++ not python

# Different potential way to write this: keep a map of blocks (based on top left coords) that 
# have at least one black square, mapped to their black square count.
# iterate the black squares and increment the count for each of the 4 blocks that the square is 
# part of. Then iterate the map and tally up the total blocks with each square count.
# Calculate the remaining 0 black square blocks -- total blocks is (m - 1) * (n - 1)

# I overcooked this one. My initial thought was correct -- each block will get repeated
# once for each black square so you can just divide each result by its own square count
# at the end. I confused myself overthinking the edges

# need to get the number of all white blocks by subtracting the rest of the results 
# from total number of blocks (m - 1) * (n - 1)

# can't be clever about bounds checking here, partial squares need to be thrown out

# making a blob of lists of lists is super fucky, if you make one typo with an extra 
# ] it will take forever to find where it is 

# can't make multi line lambda but can have a local def function

# do not initialize 2D arrays with row(list) * n. It will do a shallow copy and all rows 
# will reference the same list
# grid = [[0] * n] * m BAD
# grid = [[0] * n for _ in range(m)] good


class Solution:
    def countBlackBlocks(self, m: int, n: int, coordinates: List[List[int]]) -> List[int]:

        black = set()

        one_d = lambda r, c: r * n + c

        for r, c in coordinates: 
            black.add(one_d(r, c))
        
        res = [0] * 5
        for r, c in coordinates:

            squares = [
            [[r, c], [r, c + 1], [r + 1, c], [r + 1, c + 1]], # top left
            [[r, c], [r, c - 1], [r + 1, c], [r + 1, c - 1]], # top right
            [[r, c], [r, c + 1], [r - 1, c], [r - 1, c + 1]], # bottom left
            [[r, c], [r, c - 1], [r - 1, c], [r - 1, c - 1]]  # bottom right
            ]

            for square in squares: 
                count = 0
                valid = True
                for r, c in square:
                    # ignore squares outside the lines
                    if r < 0 or r >= m or c < 0 or c >= n:
                        valid = False
                        break

                    if one_d(r, c) in black:
                        count += 1
                
                if valid:
                    res[count] += 1
        
        for i in range(2, 5):
            res[i] = int(res[i] / i)
        res[0] = (m - 1) * (n - 1) - sum(res[1:])
        return res

