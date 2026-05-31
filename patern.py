triange_directions = {0:[1,4],1:[0,2,4,5],2:[1,4,5,6,3],3:[2,5,6],4:[0,1,2,5,7],5:[4,2,3,1,6,7,8],6:[2,3,5,7,8],7:[5,6,4,8,9],8:[7,5,6,9],9:[7,8]}

import ast
with open("NEW_NEW_eje_stats.txt","r") as file:
    stats = ast.literal_eval(file.readline())
def get_stability_score(board,index,token):
    op_dict = {"o" : "x", "x":"o"}
    op_token = op_dict[token]
    directions = [1]
    potentially_unstable = 0
    for direction in directions:
        potentiallity = 0
        move_index = index + direction
        while board[move_index]==token:
            move_index += direction
            if board[move_index] != token:
                break
        if board[move_index] == op_token:
            potentiallity -= 1
        if board[move_index] == ".":
            potentiallity += 1     
        back_index = index - direction
        while board[back_index]==token:
            back_index -= direction
            if board[back_index] != token:
                break
        if board[back_index] == "." and potentiallity < 0:
            return -1
        if board[back_index] == op_token and potentiallity > 0:
            return -1
        if board[back_index] == "." and potentiallity > 0:
            return 0
            
    if potentially_unstable == 0:
        return 1
    if potentially_unstable > 0:
        return 0
    return None

def V(data,token, e, old_e ):
    total,x_wins,drawss = data
    o_wins = total-x_wins-drawss
    diff = x_wins  if token == 1 else o_wins
    num = diff 
    denum = total
    return (num/denum)

def invert_edge(e):
    ie = ""
    for char in e:
        if char not in ["x", "o"]:
            ie += char
        else:
            ie += "x" if char == "o" else "o"
    return ie


def score_edje(eje):

    eje = eje.replace("?","")
    old_eje = eje
    total = 0
    
    x_token = 1
    o_token = -1
    if eje in stats:
        total += V(stats[eje],x_token, eje, old_eje)
        total -= V(stats[eje],o_token, eje, old_eje)
    elif eje[::-1] in stats:
        eje = eje[::-1]
        total += V(stats[eje],x_token,eje, old_eje)
        total -= V(stats[eje],o_token,eje, old_eje)
    elif invert_edge(eje) in stats:
        eje = invert_edge(eje)
        total += V(stats[eje],-1*x_token,eje, old_eje)
        total -= V(stats[eje],-1*o_token,eje, old_eje)
    elif invert_edge(eje)[::-1] in stats:
        eje = invert_edge(eje)[::-1]
        total += V(stats[eje],-1*x_token,eje, old_eje)
        total -= V(stats[eje],-1*o_token, eje, old_eje)                

    if eje == "........":
        return 0
    return total*100

from itertools import product

# Define the possible characters
characters = ['x', 'o', '.']

# Generate all possible permutations of length 10
all_permutations = product(characters, repeat=8)

# Convert the permutations to strings
all_permutations_as_strings = [''.join(p) for p in all_permutations]

# Print the first few permutations as an example


file_path = 'ex1.txt'

with open(file_path, 'w') as file:
    file.write('{')
    for i in all_permutations_as_strings:
        i_format = "?" + i + "?"
        file.write("'" + i + "'" + ":" + str(score_edje(i_format)))
        file.write(',')
    file.write('}')        
print("done")

