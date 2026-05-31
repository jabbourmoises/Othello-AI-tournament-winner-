bit_board_white = 0b0000000000000000000000000001000000001000000000000000000000000000
bit_board_black = 0b0000000000000000000000000000100000010000000000000000000000000000 


def print_bitboard(bitboard):
    for i in range(7, -1, -1):
        for j in range(7, -1, -1):
            bit_index = i * 8 + j
            bit_value = (bitboard >> bit_index) & 1
            print(bit_value, end=' ')
        print()

def print_board(string):
    rowString = ""
    for index,s in enumerate(string):
        rowString += " " + s
        #rowString += s
        if (index+1)%8 == 0:
            print(rowString)
            rowString = ""

def shift(bitboard,direction):
    masks = [
        0x7F7F7F7F7F7F7F7F,  # Right.
        0x007F7F7F7F7F7F7F,  # Down-right.
        0xFFFFFFFFFFFFFFFF,  # Down.
        0x00FEFEFEFEFEFEFE,  # Down-left.
        0xFEFEFEFEFEFEFEFE,  # Left.
        0xFEFEFEFEFEFEFE00,  # Up-left.
        0xFFFFFFFFFFFFFFFF,  # Up.
        0x7F7F7F7F7F7F7F00   # Up-right.
    ]
    lshifts = [0, 0, 0, 0, 1, 9, 8, 7]
    rshifts = [1, 9, 8, 7, 0, 0, 0, 0]
    if direction < 4:
        return (bitboard >> rshifts[direction]) & masks[direction]
    else:
        return (bitboard << lshifts[direction]) & masks[direction]
def get_list_of_indexses(sum):
    return [index for index in range(sum.bit_length()) if (sum >> index) & 1]


def bitboard_to_str(bitboard):
    black_board, white_board = bitboard
    result = ""

    for i in range(63, -1, -1):  
        bit = 1 << i

        if black_board & bit:
            result += "x"
        elif white_board & bit:
            result += "o"
        else:
            result += "."

    return result

def str_to_bitboard(othello_str):
    black_board = 0
    white_board = 0

    for i, char in enumerate(othello_str):
        row = i // 8
        col = i % 8
        bit = 1 << (row * 8 + col)

        if char == "x":
            black_board |= bit
        elif char == "o":
            white_board |= bit

    return (black_board, white_board)
    
def make_move(bitboards, token, index):
    black_bitboard, white_bitboard = bitboards

    my_bitboard = black_bitboard if token == "x" else white_bitboard
    opp_bitboard = white_bitboard if token == "x" else black_bitboard

    new_disk = 1 << index
    captured_disks = 0

    my_bitboard |= new_disk

    for dir in range(8):  # Only iterate over half the directions
        x = shift(new_disk, dir) & opp_bitboard
        shifted = shift(x, dir)

        # Combine checks for current direction and its opposite
        for _ in range(5):
            x |= shifted & opp_bitboard
            opposite_x = shift(x, dir)  # Calculate for opposite direction
            captured_disks |= (x if shift(opposite_x, dir) & my_bitboard != 0 else 0)

    return (
        captured_disks | black_bitboard | new_disk,
        white_bitboard
    ) if token == "x" else (black_bitboard, captured_disks | white_bitboard | new_disk)


def find_indexses(bitboards, token):
    black_bitboard, white_bitboard = bitboards

    my_bitboard = black_bitboard if token == "x" else white_bitboard
    opp_bitboard = white_bitboard if token == "x" else black_bitboard

    empty_space_bitboard = ~(my_bitboard | opp_bitboard)
    legal_moves = 0

    for dir in range(8):
        x = shift(my_bitboard, dir) & opp_bitboard
        
        shifted = shift(x, dir)
        for _ in range(5):
            x |= shifted & opp_bitboard

        legal_moves |= shift(x, dir) & empty_space_bitboard


    return legal_moves





print()
from time import perf_counter
board = (bit_board_black,bit_board_white) #str_to_bitboard("..xxox..x.xxoo..xxooooooxxxxooooxxooxxooxoooxoo.xoooox...xxxxxx.")
print_board("..xxox..x.xxoo..xxooooooxxxxooooxxooxxooxoooxoo.xoooox...xxxxxx.")
print()
s = perf_counter()
find_indexses(board,"x")
print(perf_counter()-s)

