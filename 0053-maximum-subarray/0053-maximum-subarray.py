class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum=nums[0]#intializing with first value not with zero beacuse array can be all negative value 
        current_sum=0

        for value in nums:
            if current_sum<0:
                current_sum=0
            current_sum+=value
            if current_sum > max_sum:
                max_sum=current_sum
        return max_sum

        
 

        