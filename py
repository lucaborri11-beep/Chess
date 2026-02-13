board=[
    ['r','h','b','q','k','b','h','r'],
    ['p','p','p','p','p','p','p','p'],
    ['.','.','.','.','.','.','.','.'],
    ['.','.','.','.','.','.','.','.'],
    ['.','.','.','.','.','.','.','.'],
    ['.','.','.','.','.','.','.','.'],
    ['P','P','P','P','P','P','P','P'],
    ['R','H','B','Q','K','B','H','R'],
    ]                       #regular chess board
turn='white'                            #sets the first turn
path=[]                   #changes based on the path of the piece in the board. It is used to find overlapping and pieces invalid moves
castling_path=[]
check_path=[]
piece_list_white = ['P', 'R', 'H', 'B', 'Q', 'K']
piece_list_black = ['p', 'r', 'h', 'b', 'q', 'k']
input_to_coordinates = {
    'a1':[0,0], 'b1':[0,1], 'c1':[0,2], 'd1':[0,3], 'e1':[0,4], 'f1':[0,5], 'g1':[0,6], 'h1':[0,7],
    'a2':[1,0], 'b2':[1,1], 'c2':[1,2], 'd2':[1,3], 'e2':[1,4], 'f2':[1,5], 'g2':[1,6], 'h2':[1,7],
    'a3':[2,0], 'b3':[2,1], 'c3':[2,2], 'd3':[2,3], 'e3':[2,4], 'f3':[2,5], 'g3':[2,6], 'h3':[2,7],
    'a4':[3,0], 'b4':[3,1], 'c4':[3,2], 'd4':[3,3], 'e4':[3,4], 'f4':[3,5], 'g4':[3,6], 'h4':[3,7],
    'a5':[4,0], 'b5':[4,1], 'c5':[4,2], 'd5':[4,3], 'e5':[4,4], 'f5':[4,5], 'g5':[4,6], 'h5':[4,7],
    'a6':[5,0], 'b6':[5,1], 'c6':[5,2], 'd6':[5,3], 'e6':[5,4], 'f6':[5,5], 'g6':[5,6], 'h6':[5,7],
    'a7':[6,0], 'b7':[6,1], 'c7':[6,2], 'd7':[6,3], 'e7':[6,4], 'f7':[6,5], 'g7':[6,6], 'h7':[6,7],
    'a8':[7,0], 'b8':[7,1], 'c8':[7,2], 'd8':[7,3], 'e8':[7,4], 'f8':[7,5], 'g8':[7,6], 'h8':[7,7],
}          #every input transformed into 2 coordinates
place_dict = {}   #dictionary of positions and what they contain
piece_list=[]
white_king_moved=False
black_king_moved=False
white_rook_left_moved=False
black_rook_left_moved=False
white_rook_right_moved=False
black_rook_right_moved=False
#castling
white_left = False
white_right = False
black_left = False
black_right = False
def path_clear(lst):
    for i in lst:
        lst.remove(i)
    return lst
def path_create(fr,fc,tr,tc):     #creates a path to check if it is overlapping with anything
    path_clear(path)
    if fr==tr and fc!=tc:
        if tc>fc:
            for piece in range(1,abs(tc-fc)+1):
                path.append(board[fr][fc+piece])
        elif tc<fc:
            for piece in range(1,abs(tc-fc)+1):
                path.append(board[fr][fc-piece])
    elif fr!=tr and fc==tc:
        if tr>fr:
            for piece in range(1,abs(tr-fr)+1):
                path.append(board[fr+piece][fc])
        if tr<fr:
            for piece in range(1,abs(tr-fr)+1):
                path.append(board[fr-piece][fc])
    elif fr!=tr and fc!=tc:
        if legal_horse_move(fr,fc,tr,tc):
            return None
        elif legal_bishop_move(fr,fc,tr,tc):
            if tr<fr and tc>fc:
                for x in range(1,abs(tr-fr)+1):
                    path.append(board[fr-x][fc+x])
            elif tr>fr and tc<fc:
                for x in range(1,abs(tr-fr)+1):
                    path.append(board[fr+x][fc-x])
            elif tr>fr and tc>fc:
                for x in range(1,abs(tr-fr)+1):
                    path.append(board[fr+x][fc+x])
            elif tr<fr and tc<fc:
                for x in range(1,abs(tr-fr)+1):
                    path.append(board[fr-x][fc-x])
        else:
            return None
    return None
def castling_path_create(fr,fc,tr,tc):     #creates a path to check if castling is possible
    path_clear(castling_path)
    if fr==tr and fc!=tc:
        if tc>fc:
            for piece in range(1,abs(tc-fc)):
                castling_path.append(board[fr][fc+piece])
        elif tc<fc:
            for piece in range(1,abs(tc-fc)):
                castling_path.append(board[fr][fc-piece])
    elif fr!=tr and fc==tc:
        if tr>fr:
            for piece in range(1,abs(tr-fr)):
                castling_path.append(board[fr+piece][fc])
        if tr<fr:
            for piece in range(1,abs(tr-fr)):
                castling_path.append(board[fr-piece][fc])
    elif fr!=tr and fc!=tc:
        if legal_horse_move(fr,fc,tr,tc):
            return None
        elif legal_bishop_move(fr,fc,tr,tc):
            if tr<fr and tc>fc:
                for x in range(1,abs(tr-fr)):
                    castling_path.append(board[fr-x][fc+x])
            elif tr>fr and tc<fc:
                for x in range(1,abs(tr-fr)):
                    castling_path.append(board[fr+x][fc-x])
            elif tr>fr and tc>fc:
                for x in range(1,abs(tr-fr)):
                    castling_path.append(board[fr+x][fc+x])
            elif tr<fr and tc<fc:
                for x in range(1,abs(tr-fr)):
                    castling_path.append(board[fr-x][fc-x])
        else:
            return None
    return None
def is_clear(lst):
    for piece in lst:
        if piece!='.':
            return False
        else: continue
    return True
def check_pawn_eat_white(tr,tc):
    for piece in piece_list_black:
        if board[tr][tc]==piece:
            return True
        else: continue
    return False
def check_pawn_eat_black(tr,tc):
    for piece in piece_list_white:
        if board[tr][tc]==piece:
            return True
        else: continue
    return False
def snapshot_board():          #takes a snapshot of the board. Could be used for future.
    for i in range(8):
         for j in range(8):
             piece_list.append(board[i][j])
def scan_board():         #creates a place-piece dictionary of the format: a1:'R'
    global place_dict
    files = "abcdefgh"
    for rank in range(8):          # rank 0 → 7  (1 → 8)
        for file in range(8):      # file 0 → 7  (a → h)
            square = files[file] + str(rank + 1)
            place_dict[square] = board[rank][file]
    return place_dict
def show():            #prints out the board
    for i in range(8):
        print(board[i])
    print()
def pawn_eating_move_white(fr,fc,tr,tc):
    if tr==fr-1 and (tc==fc+1 or tc==fc-1):
        return True
    else: return False
def pawn_eating_move_black(fr,fc,tr,tc):
    if tr==fr+1 and (tc==fc+1 or tc==fc-1):
        return True
    else: return False
def legal_pawn_move_w_1(fr,fc,tr,tc):                       #check function for a legal pawn move on the first attempt
    if tr==fr-1 and tc==fc or tr==fr-2 and tc==fc:
        return True
    else: return False
def legal_pawn_move_w_2(fr,fc,tr,tc):           #same for black
    if tr == fr - 1 and tc == fc:
        return True
    else: return False
def legal_pawn_move_b_1(fr,fc,tr,tc):                       #check function for a legal pawn move on the first attempt
    if tr==fr+1 and tc==fc or tr==fr+2 and tc==fc:
        return True
    else: return False
def legal_pawn_move_b_2(fr,fc,tr,tc):         #same for black
    if tr == fr + 1 and tc == fc:
        return True
    else: return False
def legal_bishop_move(fr,fc,tr,tc):                     #check function for bishop
    for x in range(9):
        if (tr==fr+x or tr==fr-x) and (tc==fc+x or tc==fc-x):
            return True
        else:
            continue
    return False
def legal_rook_move(fr,fc,tr,tc):                 #for rook
    for x in range(9):
        if (tr==fr+x and tc==fc) or (tr==fr-x and tc==fc) or (tc==fc+x and tr==fr) or (tc==fc-x and tr==fr):
            return True
        else:
            continue
    return False
def legal_horse_move(fr,fc,tr,tc):                #for horse
    if (tr==fr-1 and tc==fc+2) or (tr==fr+1 and tc==fc+2) or (tr==fr+2 and tc==fc+1) or (tr==fr+2 and tc==fc-1) or (tr==fr+1 and tc==fc-2) or (tr==fr-1 and tc==fc-2) or (tr==fr-2 and tc==fc-1) or (tr==fr-2 and tc==fc+1):
        return True
    else:
        return False
def legal_queen_move(fr,fc,tr,tc):              #for queen
    if legal_rook_move(fr,fc,tr,tc) or legal_bishop_move(fr,fc,tr,tc):
        return True
    else:
        return False
def legal_king_move(fr,fc,tr,tc):                  #for king
    if (tr==fr+1 and tc==fc) or (tr==fr-1 and tc==fc) or (tr==fr and tc==fc+1) or (tr==fr and tc==fc-1) or (tr==fr-1 and tc==fc+1) or (tr==fr+1 and tc==fc+1) or (tr==fr+1 and tc==fc-1) or (tr==fr-1 and tc==fc-1):
        return True
    else: return False
def check_castling(fr,fc,tr,tc):
    global white_left,white_right,black_left,black_right
    castling=False
    castling_path_create(fr,fc,tr,tc)
    if white_king_moved==False and white_rook_left_moved==False and (tr==7 and tc==1) and is_clear(castling_path) and (fr==7 and fc==4):
        move_piece(7,0,7,2)
        castling=True
        white_left=True
    elif white_king_moved==False and white_rook_right_moved==False and (tr==7 and tc==6) and is_clear(castling_path) and (fr==7 and fc==4):
        move_piece(7,7,7,5)
        castling=True
        white_right=True
    elif black_king_moved==False and black_rook_left_moved==False and (tr==0 and tc==1) and is_clear(castling_path) and (fr==0 and fc==4):
        move_piece(0,0,0,2)
        castling=True
        black_left=True
    elif black_king_moved==False and black_rook_right_moved==False and (tr==0 and tc==6) and is_clear(castling_path) and (fr==0 and fc==4):
        move_piece(0,7,0,5)
        black_right=True
    else:
        castling=False
    return castling
def castling_move():
    if white_left or white_right or black_left or black_right:
        return True
    else: return False
def is_legal(fr,fc,tr,tc):                      #general checking legal move function
    castling=check_castling(fr,fc,tr,tc)
    if board[fr][fc]==".":
        return False
    else:
        if board[fr][fc]=="P":
            if fr==6:
                return legal_pawn_move_w_1(fr, fc, tr, tc)
            elif check_pawn_eat_white(tr,tc):
                return pawn_eating_move_white(fr,fc,tr,tc)
            else:
                return legal_pawn_move_w_2(fr, fc, tr, tc)
        elif board[fr][fc] == "p":
            if fr==1:
                return legal_pawn_move_b_1(fr, fc, tr, tc)
            elif check_pawn_eat_black(tr,tc):
                return pawn_eating_move_black(fr,fc,tr,tc)
            else:
                return legal_pawn_move_b_2(fr, fc, tr, tc)
        elif board[fr][fc]=="H" or board[fr][fc]=="h":
            return legal_horse_move(fr, fc, tr, tc)
        elif board[fr][fc]=="B" or board[fr][fc]=="b":
            return legal_bishop_move(fr, fc, tr, tc)
        elif board[fr][fc]=='R' or board[fr][fc]=='r':
            return legal_rook_move(fr,fc,tr,tc)
        elif board[fr][fc]=='Q' or board[fr][fc]=='q':
            return legal_queen_move(fr, fc, tr, tc)
        elif board[fr][fc] == 'K' or board[fr][fc] == 'k':
            if not castling:
                return legal_king_move(fr, fc, tr, tc)
            if castling:
                return castling_move()
        return None
def move_piece(fr, fc, tr, tc):         #only the coder can use this function in its raw form
    global white_king_moved, black_king_moved, white_rook_left_moved, black_rook_left_moved,white_rook_right_moved, black_rook_right_moved
    piece = board[fr][fc]
    if piece=='K' and fr==7 and fc==4:
        white_king_moved=True
    elif piece=='k' and fr==0 and fc==4:
        black_king_moved=True
    elif piece=='R' and fr==7 and fc==0:
        white_rook_left_moved=True
    elif piece=='R' and fr==7 and fc==7:
        white_rook_right_moved=True
    elif piece=='r' and fr==0 and fc==0:
        black_rook_left_moved=True
    elif piece=='r' and fr==0 and fc==7:
        black_rook_right_moved=True
    board[fr][fc] = "."
    board[tr][tc] = piece
    return board
def turn_switch():      #changes the turn
    global turn
    if turn=='white':
        turn='black'
    else:
        turn='white'
    return turn

def check_turn(user_start):     #checks if the move was white or black and makes
    global piece_list_black,piece_list_white
    scan_board()
    if turn == 'white':
        for white_piece in piece_list_white:
            if place_dict[user_start] == white_piece:
                return True
            else:
                continue
        return False
    elif turn == 'black':
        for black_piece in piece_list_black:
            if place_dict[user_start] == black_piece:
                return True
            else:
                continue
        return False
    return None
def check_the_path():            #checks if black and white turns are being respected
    if turn=='white':
        for piece in piece_list_white:
            for place in path:
                if piece==place:
                    return False
                else:
                    continue
        return True
    elif turn=='black':
        for piece in piece_list_black:
            for place in path:
                if piece == place:
                    return False
                else:
                    continue
        return True
    return None

# CHECK AND CHECKMATE
def find_king(color):
    if color=='white':
        target='K'
        for row in board:
            for column in row:
                if column==target:
                    return row, column
                else:continue
    elif color=='black':
        target = 'k'
        for row in board:
            for column in row:
                if column == target:
                    return row, column
                else:
                    continue
    return None
#this finds the position of the king based on the color
#find the king based on the turn
#find the attack squares of the opponent piece
#if one has a king in it, check if the move makes it so the path is not clear anymore or not
def move_leaves_king_in_check(fr,fc,tr,tc):
    king_r,king_c=find_king(turn)
    if turn==
    



def user_move_piece():              #makes the users input move piece
    global turn
    show()
    print('format example: c4 to b1. All lowercase')
    while True:
        user_place_start = input('place: ')
        print('to ', end="")
        user_place_end = input('place: ')
        path_create(input_to_coordinates[user_place_start][0], input_to_coordinates[user_place_start][1],
                        input_to_coordinates[user_place_end][0], input_to_coordinates[user_place_end][1])
        if check_turn(user_place_start):
            if is_legal(input_to_coordinates[user_place_start][0], input_to_coordinates[user_place_start][1],
                        input_to_coordinates[user_place_end][0], input_to_coordinates[user_place_end][1]) and check_the_path():
                move_piece(input_to_coordinates[user_place_start][0], input_to_coordinates[user_place_start][1],
                           input_to_coordinates[user_place_end][0], input_to_coordinates[user_place_end][1])
                turn = turn_switch()
                show()
            else:
                print('invalid move, try again')
                continue
        else:
            print('{} has to move'.format(turn))
            continue
user_move_piece()
#rules to add
#en passant check and keep
#check and possible moves
#checkmate control variable
#pieces to bit emojis
#50 move rule
#stall
