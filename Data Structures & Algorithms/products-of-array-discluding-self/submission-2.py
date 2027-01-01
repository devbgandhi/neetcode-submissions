class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #create res
        n = len(nums)
        res = [1]*n
        #left
        left = 1 
        for i in range(n):
            res[i] = res[i] * left
            left = left * nums[i] 
            
        #right
        right = 1
        for i in range(n-1, -1, -1):
            res[i] *= right
            right = right * nums[i]
        
        return res