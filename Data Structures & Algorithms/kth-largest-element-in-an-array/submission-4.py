class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        lens = len(nums)

        heapq.heapify(nums)

        for _ in range(lens - k):
            heapq.heappop(nums)

        # 5 6 1 2

        # for n in nums:
        #     if len(heap) >= k:
        #         heapq.heappop(heap)

        #     heapq.heappush(heap, n)

        return nums[0]