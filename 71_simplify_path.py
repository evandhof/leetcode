# utterly trivial, just note that they allow the edge case of navitating above / and want 
# you to just treat it as staying at /

class Solution:
    def simplifyPath(self, path: str) -> str:
        
        res = deque()

        for dir in path.split('/'):
            if dir == '':
                continue
            
            if dir == '.':
                continue
            
            if dir == '..':
                if len(res) != 0:
                    res.pop()
                continue
            
            res.append(dir)
        
        return '/' + '/'.join(res)
