# problem is poorly specified -- you must not use the same triplet multiple times
# even if the same number shows up at multiple different indices

# O(n^2) is sufficient, there are multiple possible solutions.
# can use a hash table then iterate pairs and find the matchin index in the table,
# use a set to deduplicate the triplets

# can also sort list then iterate over the first val in triplet,
#       then set 2 pointers at left and right ends of remaining range. 
#       decide which pointer to move based on whether current total is too high or too low
#       if a match is found, increment/decrement both pointers until they reach new values
#       to avoid duplicates.
# when incrementing outer most value, increment until it reaches a new value to avoid dupes

# degenerate edge case: absurd number of duplicates that you can't use. Parse the input 
# once first and copy only the first 3 occurences (or 3 for 0 but 2 for anything else) of each number

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        # can't repeat a triplet even if the numbers show up in multiple indexes,
        # so just discard any numbers beyond the 3rd occurence
        occurences = {}
        new_nums = []
        for num in nums:
            if num not in occurences:
                occurences[num] = 1
            else:
                occurences[num] += 1

            if occurences[num] <= 3:
                new_nums.append(num)
        
        nums = new_nums
        nums.sort()

        triplets = []
        for i in range(len(nums) - 2):
            if i - 1 >= 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = len(nums) - 1

            while (j < k):
                if nums[i] + nums[j] + nums[k] == 0:
                    triplets.append([nums[i], nums[j], nums[k]])
                    j0 = nums[j]
                    k0 = nums[k]
                    while(j < k and nums[j] == j0):
                        j += 1
                    while(j < k and nums[k] == k0):
                        k -= 1
                else:
                    if nums[i] + nums[j] + nums[k] < 0:
                        j += 1
                    else:
                        k -= 1

        return triplets 
