
# brute force is fine, don't need to do anything clever
# gotchas: 
#   board direction is reversed from indexing -- for gravity iterate from end of rows to beginning
#   ignore 0's when checking for rows to crush

def valid_and_same(r, c, v, board):
    if r < 0 or c < 0:
        return False
    if r >= len(board) or c >= len(board[0]):
        return False
    return v == board[r][c]

def crush(board: List[List[int]]):
    modified = False

    to_delete = []
    for r in range(len(board)):
        for c in range(len(board[r])):
            if board[r][c] == 0:
                continue 
            consecutive_horizontal = 1
            if valid_and_same(r, c - 1, board[r][c], board):
                consecutive_horizontal += 1
                if valid_and_same(r, c - 2, board[r][c], board):
                    consecutive_horizontal += 1
            if valid_and_same(r, c + 1, board[r][c], board):
                consecutive_horizontal += 1
                if valid_and_same(r, c + 2, board[r][c], board):
                    consecutive_horizontal += 1
            
            consecutive_vertical = 1
            if valid_and_same(r - 1, c, board[r][c], board):
                consecutive_vertical += 1 
                if valid_and_same(r - 2, c, board[r][c], board):
                    consecutive_vertical += 1
            if valid_and_same(r + 1, c, board[r][c], board):
                consecutive_vertical += 1
                if valid_and_same(r + 2, c, board[r][c], board):
                    consecutive_vertical += 1
            
            if consecutive_horizontal >= 3 or consecutive_vertical >= 3:
                to_delete.append((r, c))
                modified = True
    
    for r, c in to_delete:
        board[r][c] = 0    

    # print("\ncrush applied:")
    # for row in board:
    #     print("\t".join([str(r) for r in row]))

    # apply gravity
    for c in range(len(board[0])):
        empty = None 
        for r in range(len(board) - 1, -1, -1):
            if empty == None and board[r][c] == 0:
                empty = r
            elif empty != None and board[r][c] != 0:
                board[empty][c] = board[r][c]
                board[r][c] = 0
                empty -= 1

    # print("\ngravity applied:")
    # for row in board:
    #     print("\t".join([str(r) for r in row]))

    return board, modified



class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        if len(board) == 0:
            return board
        if len(board[0]) == 0:
            return board

        # print("initial board:")
        # for row in board:
        #     print("\t".join([str(r) for r in row]))

        done = False
        while not done:
            board, modified = crush(board)
            done = not modified
        return board
