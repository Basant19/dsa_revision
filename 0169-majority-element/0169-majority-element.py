class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count=0
        candidate=None 
        for numbers in nums :
            
            if count==0:
                candidate=numbers
            if candidate==numbers:
                count +=1
            else :
                count -=1
        return candidate 
   

        