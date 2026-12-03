class Solution:
    # def findTargetSumWays(self, nums: List[int], target: int) -> int:
        

    #     res = [0]
    #     def dfs(i, t):

    #         if i >= len(nums):
    #             if t == target:
    #                 res[0] += 1
    #             return

    #         dfs(i + 1, t + nums[i])
    #         dfs(i + 1, t - nums[i])


    #     dfs(0, 0)
    #     return res[0]

    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        

        dp = {}
        def dfs(i, t):

            if (i, t) in dp:
                return dp[(i, t)]

            if i == len(nums):
                if t == target:
                    return 1
                return 0

            dp[(i, t)] = dfs(i + 1, t + nums[i]) + dfs(i + 1, t - nums[i])
            return dp[(i, t)]

        return dfs(0, 0)