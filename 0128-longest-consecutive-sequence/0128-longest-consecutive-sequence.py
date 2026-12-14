class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        unique_element_set=set(nums)
        longest_sequence=0

        for num in unique_element_set:
            #counting is started if num is first element of a sequence
            if (num-1) not in unique_element_set:
                current_num=num
                current_streak=1

                while (current_num+1) in unique_element_set:
                    current_num+=1
                    current_streak+=1

                longest_sequence=max(longest_sequence,current_streak)

        return longest_sequence 
            

        