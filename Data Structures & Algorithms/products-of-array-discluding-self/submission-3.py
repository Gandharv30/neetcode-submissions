class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        pre,suff = 1,1
        
        for i in range(len(nums)):
            res[i] = pre
            pre = pre * nums[i]

        for i in range(len(nums)-1,-1,-1):
            res[i] *= suff
            suff = suff*nums[i]
        return res
        