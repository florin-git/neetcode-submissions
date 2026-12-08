class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        

        # -4 -1 -1 0 1 2 
        nums.sort()
        res = []
        for i in range(len(nums)):
            a = nums[i]
            if a > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                s = nums[l] + nums[r]

                if a + s > 0:
                    r -= 1
                elif a + s < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l - 1] == nums[l]:
                        l += 1
                    


        return res









