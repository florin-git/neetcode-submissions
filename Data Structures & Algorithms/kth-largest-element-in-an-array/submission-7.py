class Solution:
    # Quick Select
    # time: O(n) on average, O(n**2) worst case
    # space: O(n)
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        # index where the pivot should be
        k = len(nums) - k

        def quick_select(l, r):
            pivot, p = nums[r], l

            for i in range(l, r):
                # all numbers smaller than or equal to the pivot go left
                if nums[i] <= pivot:
                    nums[p], nums[i] = nums[i], nums[p] # swap
                    p += 1

            # now we swap the pivot such that every element
            # to its left is smaller than the pivot, and all elements
            # at its right are bigger
            nums[p], nums[r] = nums[r], nums[p]

            if p > k: # run quick select on the left partition
                return quick_select(l, p - 1)
            elif p < k:
                return quick_select(p + 1, r)
            else:
                return nums[p] # this is the k-th largest element

        return quick_select(0, len(nums) - 1)
