"""
fixed layout assumption 5x6 A->Z
"""


# def calculate_distance(s):
#     row,col=0,0
#     dist=0
    
#     for char in s:
#         index=ord(char)-ord('A')
        
#         new_row=index//6
#         new_col=index%6
        
#         dist+=abs(new_row-row) + abs(new_col-col)
        
#         row=new_row
#         col=new_col
        
#     return dist


# print(calculate_distance("HIC")) #4


""" 
if the keyaborad layout is specific

eg : keyboard = [
    "QWERTYUIOP",
    "ASDFGHJKL",
    "ZXCVBNM"
]

"""

def calculate_distance(word,keyboard):
    positions={}
    
    
    for r in range(len(keyboard)):
        for c in range(len(keyboard[r])):
            positions[keyboard[r][c]]=(r,c)

    row,col=positions["A"]
    dist=0
    
    for char in word:
        new_row,new_col=positions[char]
        
        dist+=abs(new_row-row)+abs(new_col-col)
        
        row=new_row
        col=new_col
        
    return dist

keyboard = [
    "QWERTYUIOP",
    "ASDFGHJKL",
    "ZXCVBNM"
]

print(calculate_distance("CAT", keyboard))  # 11
print(calculate_distance("AAA", keyboard))  # 0
print(calculate_distance("ASD", keyboard))  # 2
print(calculate_distance("Q", keyboard))    # 1
print(calculate_distance("Z", keyboard))    # 1
print(calculate_distance("", keyboard))     # 0
    