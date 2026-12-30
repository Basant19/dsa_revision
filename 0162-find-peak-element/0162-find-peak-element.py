class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        low=0
        high=len(nums)-1
        while low<high:
            mid=(low+high)//2
            #increasing slope
            if nums[mid]<nums[mid+1]:
                low=mid+1
            #decreasing slope
            else :
                high=mid
        return low