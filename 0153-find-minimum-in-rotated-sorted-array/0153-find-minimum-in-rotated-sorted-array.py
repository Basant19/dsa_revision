class Solution:
    def findMin(self, nums: list[int]) -> int:
        low=0 
        high=len (nums)-1
        
        while low<high:
            mid=(low+high)//2
            #minimum is to the right so move low towards right
            if nums[mid]>nums[high]:
                low=mid+1
            #minimum is at the mid or in the left half
            else:
                high=mid
        return nums[low]