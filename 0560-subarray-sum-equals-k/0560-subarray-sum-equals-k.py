class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        #using this concept current sum - previous sum =k ; previous sum= current sum - k

        count =0
        currenttotalsum=0

        seensums={0:1}
        for num in nums:
            currenttotalsum+=num
            previoussum=currenttotalsum-k

            if previoussum in seensums:
                count=count+seensums[previoussum]

            if currenttotalsum in seensums:
                seensums[currenttotalsum]+=1
            else :
                seensums[currenttotalsum]=1
        return count