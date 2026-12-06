class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res=[]
        top=0
        bottom =len (matrix)-1
        left=0
        right=len (matrix[0])-1
        while top <=bottom and left <=right:
            #traverse left to right along the top boundary
            for col in range (left, right +1):
                res.append (matrix[top][col])
            top +=1
            # traverse from top to bottom along the right boundary 
            for row in range (top, bottom +1):
                res.append (matrix [row][right])
            right -=1

            #traverse from right to left along bottom boundary

            if top <=bottom :
                for col in range (right,left -1 , -1):
                    res.append (matrix [bottom][col])
                bottom -=1
                    
            #traverse from bottom to top aalong the left boundary 
            if left <=right :
                for row in range (bottom, top -1 , -1):
                    res.append (matrix[row][left])
                left +=1
        return res

            
        
    




        