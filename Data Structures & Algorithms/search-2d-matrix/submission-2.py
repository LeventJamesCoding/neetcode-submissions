from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        rows = len(matrix)
        cols = len(matrix[0]) 
        
        
        row_start, row_end = 0, rows - 1
        target_row_index = -1

        while row_start <= row_end:
            mid_row = (row_start + row_end) // 2
            
            if matrix[mid_row][cols - 1] < target:
                row_start = mid_row + 1
            elif matrix[mid_row][0] > target:
                row_end = mid_row - 1
            else:
                target_row_index = mid_row
                break
        
        if target_row_index == -1:
            return False

        
        row_to_search = matrix[target_row_index]
        
        left, right = 0, cols - 1
        
        while left <= right:
            mid_col = (left + right) // 2
            
            if row_to_search[mid_col] == target:
                return True
            elif row_to_search[mid_col] < target:
                left = mid_col + 1
            else: 
                right = mid_col - 1
                
        return False