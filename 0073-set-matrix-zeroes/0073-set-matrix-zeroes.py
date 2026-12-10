class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        total_rows=len (matrix)
        total_cols=len (matrix[0])

        first_row_has_zero=False
        for col in range (total_cols):
            if matrix[0][col]==0:
                first_row_has_zero=True
            
        first_col_has_zero=False
        for row in range (total_rows):
            if matrix[row][0]==0:
                first_col_has_zero=True

        for row in range (1,total_rows):
            for col in range (1,total_cols):
                if matrix[row][col]==0:
                    matrix[row][0]=0
                    matrix[0][col]=0
        
        for row in range (1,total_rows):
            for col in range (1,total_cols):
                if matrix[row][0]==0 or matrix[0][col]==0:
                    matrix[row][col]=0

        if first_row_has_zero:
            for col in range (total_cols):
                matrix[0][col]=0
        
        if first_col_has_zero:
            for row in range (total_rows):
                matrix[row][0]=0


