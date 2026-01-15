# You want to accumulate as many numbers as possible, but if you end with a negative amount
# then you need to cull out one of the negative endpoints. You've already checked up to the last negative,
# need to add checking for since the first negative. When you hit a 0 do final checks then reset and start over

# relatively straightforward but just obnoxious to write and handle all the conditions you need 
# to check. I wrote this really messy. Probably easier to just keep a separate counter for 
# since first negative 

# another easy solution is to just to a 2nd pass in reverse 

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        maximum = 0
        
        first_neg = None
        last_neg = None
        curr = 1
        since_last_neg = 1
        until_first_neg = 1
        for i, num in enumerate(nums):
            if num != 0:
                curr = curr * num
                maximum = max(curr, maximum)
                #print(f"{i}: {maximum}")
                since_last_neg *= num
                if first_neg is None:
                    until_first_neg *= num   

            if num == 0:
                if curr < 0:
                    if first_neg == last_neg and last_neg != i - 1:
                        maximum = max(maximum, since_last_neg)
                        #print(f"{i}: since last neg {since_last_neg}")
                    elif first_neg != i - 1:
                        # already tried without last neg on, must try without up to first neg
                        maximum = max(maximum, curr / until_first_neg)
                        #print(f"{i}: since first neg {curr / until_first_neg}")
                        #print(f"{i}: curr {curr} until_first_neg {until_first_neg}")

                curr = 1
                first_neg = None
                last_neg = None
                since_last_neg = 1
                until_first_neg = 1
                continue
         
            if num < 0:
                last_neg = i
                since_last_neg = 1
                if first_neg is None:
                    first_neg = i

        if curr < 0:
            if first_neg == last_neg and last_neg != len(nums) - 1:
                maximum = max(maximum, since_last_neg)
                #print(f"end: since last neg {since_last_neg}")
            elif first_neg != len(nums) - 1:
                # already tried without last neg on, must try without up to first neg
                maximum = max(maximum, curr / until_first_neg)
                #print(f"end: since first neg {curr / until_first_neg}")

        return int(maximum)


