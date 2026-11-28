class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        k=len (nums)+1
        for lost_numbers in range  (0,k) :
            if lost_numbers not in nums:
                return lost_numbers
