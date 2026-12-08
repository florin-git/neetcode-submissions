class Solution:
    # time: O(n^2)
    # space: O(1)
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res = []

        nums.sort()
        i = 0
        while i < len(nums) - 2:
            a = nums[i]

            if a > 0: # since the array is sorted, the remaing nums are only positive
                break

            # skip duplicate values
            if i > 0 and a == nums[i - 1]:
                i += 1
                continue

            l, r = i + 1, len(nums) - 1

            while l < r:
                curr_sum = a + nums[l] + nums[r]

                if curr_sum > 0:
                    r -= 1
                elif curr_sum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    # r -= 1  # this is updated by the other conditions
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1

            i += 1

        return res








