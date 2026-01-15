# fucking crazy. They accept the full on brute force solution where you just populate the full
# memory array and scan it for every insert (you still keep a map[id] -> (start, end) for 
# the allocated blocks to allow efficient freeing)

# actual optimal solution is ordered map[start, end] of free blocks plus 
# unordered map[id, [(start, end), (start, end)]] of allocated blocks

# python has sortedcontainers.SortedDict https://grantjenks.com/docs/sortedcontainers/sorteddict.html
# but honestly probably easier to just do it in c++ with unordered_map 

class Allocator:

    def __init__(self, n: int):
        self.mem = [-1] * n
        self.blocks = defaultdict(list)

    def allocate(self, size: int, mID: int) -> int:
        cnt = 0
        for i in range(len(self.mem)):
            if self.mem[i] == -1: 
                cnt += 1
            else:
                cnt = 0
            if cnt == size:
                self.mem[i+1-cnt:i+1] = [mID] * cnt
                self.blocks[mID].extend(list(range(i+1-cnt,i+1)))
                return i+1-cnt
        return -1

    def freeMemory(self, mID: int) -> int:
        r = len(self.blocks[mID])
        for i in self.blocks[mID]:
            self.mem[i] = -1
        self.blocks[mID] = []
        return r

# Your Allocator object will be instantiated and called as such:
# obj = Allocator(n)
# param_1 = obj.allocate(size,mID)
# param_2 = obj.freeMemory(mID)
