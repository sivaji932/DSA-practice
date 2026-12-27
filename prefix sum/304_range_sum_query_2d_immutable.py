"""
About Problem:

LeetCode 304  Range Sum Query 2D - Immutable
Difficulty: Medium

Problem: Given a 2D matrix matrix, calculate the sum of elements inside a
rectangular region defined by its upper-left corner (row1, col1) and lower-right corner (row2, col2), inclusive.

---------------------------------------------------------------------------------------------------------------
Diagramtic representation

prefix formation outline:

 top_left        top
        +----+----+
        |    |    |
        +----+----+
        |    |    |
   left +----+----+


prefix array accessing:

  top_left       top
        c1        c2
        +----+----+
     (r1)    |    |
        +----+----+
     (r2)    | X  |
   left +----+----+
        
        X=total
        

"""

class NumMatrix:

    def __init__(self, matrix):
        #safety check
        if not matrix or not matrix[0]:
            self.prefix=None
            return
        
        m=len(matrix)
        n=len(matrix[0])
        self.prefix=[[0]* n  for _ in range(m) ]
        
        for i in range(m):
            for j in range(n):
                top= self.prefix[i-1][j] if i>0 else 0
                left= self.prefix[i][j-1] if j>0 else 0
                #adding the top and left prefix sums counts the top-left overlap twiceand requires subtracting it once.
                top_left= self.prefix[i-1][j-1] if (i>0 and j>0) else 0 
                
                self.prefix[i][j]=matrix[i][j]+top+left-top_left
                               

    def sumRegion(self, row1, col1, row2, col2):
        if self.prefix is None:
            return 0
        
        total= self.prefix[row2][col2] 
        top= self.prefix[row1-1][col2] if row1>0 else 0
        left= self.prefix[row2][col1-1] if col1>0 else 0
        
        """Because those two subtracted regions overlap in the top-left corner,
           that corner gets subtracted twice, so you add this back once"""
        top_left= self.prefix[row1-1][col1-1] if(row1>0 and col1>0) else 0
        
        return total-top-left+top_left
        
        
matrix = [
    [3, 0, 1, 4, 2],
    [5, 6, 3, 2, 1],
    [1, 2, 0, 1, 5],
    [4, 1, 0, 1, 7],
    [1, 0, 3, 0, 5]
]

obj = NumMatrix(matrix)

test_cases = [
    (2, 1, 4, 3, 8),
    (1, 1, 2, 2, 11),
    (1, 2, 2, 4, 12),
    (0, 0, 4, 4, 58),
    (0, 0, 0, 0, 3),
]

passed = 0

for i, (r1, c1, r2, c2, expected) in enumerate(test_cases, 1):
    actual = obj.sumRegion(r1, c1, r2, c2)

    if actual == expected:
        print(f"Test Case {i}: PASSED")
        passed += 1
    else:
        print(f"Test Case {i}: FAILED | Expected: {expected}, Got: {actual}")

print(f"\n{passed}/{len(test_cases)} PASSED")