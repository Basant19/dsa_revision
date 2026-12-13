class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n=len (nums)
        ind=-1 #break point 
        #finding break point 
        for i in range (n-2,-1,-1):
            if nums [i]<nums[i+1]:
                ind=i
                break
        #edge case if no break point meaning array in descending order 
        if ind==-1:
            nums.reverse()
            return 
        
        #find next greater integer just close to break point 
        for i in range (n-1, ind , -1):
            if nums [i]>nums[ind]:
                nums[i],nums[ind]=nums[ind],nums[i]
                break
        #reverse the right remaing half to place in sorted order 
        nums[ind+1:]=reversed (nums[ind+1:])