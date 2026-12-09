class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        #first row already filled with triangle 
        triangle=[[1]]
        #other row making 
        for i in range (1, numRows):
            prev_row=triangle[i-1] #prev_row or above whose value to be added 
            new_row=[1] #row starting with 1

            #add the pairs of numbers from the above 
            for j in range (len(prev_row)-1):
                sum_above=prev_row[j]+prev_row[j+1]
                new_row.append(sum_above)
            #every row ends with 1 
            new_row.append(1)
            triangle.append (new_row)
        return triangle

    