def longestConsecutive(nums):
    if len(nums) == 0:
        return 0

    starts = {}
    ends = {}
    seen = set()

    for num in nums:
        if num in seen:
            continue
        seen.add(num)

        if num + 1 in starts and num - 1 in ends:
            start2 = num + 1
            end1 = num - 1
            start1 = end1 - ends[end1] + 1
            end2 = start2 + starts[start2] - 1
            
            length = starts[start1] + starts[start2] + 1
            starts[start1] = length
            ends[end2] = length
            del starts[start2]
            del ends[end1]
        if num + 1 in starts:
            starts[num] = starts[num + 1] + 1
            del starts[num + 1]
            end = num + starts[num] - 1
            assert(end in ends)
            ends[end] += 1
        elif num - 1 in ends:
            ends[num] = ends[num - 1] + 1
            del ends[num - 1]
            start = num - ends[num] + 1
            starts[start] += 1
        else:
            starts[num] = 1
            ends[num] = 1
    
    assert max(starts.values()) == max(ends.values())
    return max(starts.values())

test = [100,4,200,1,3,2]

test = [-7,-1,3,-9,-4,7,-3,2,4,9,4,-9,8,-7,5,-1,-7]

res = longestConsecutive(test)
print(res)
