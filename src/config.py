#config.py 


#screen
WIDTH, HEIGHT = 400, 400

#colors
BLACK = (0, 0, 0)
LIGHT = (240, 217, 181)
DARK = (181, 136, 99)
GREEN = (20, 85, 30)

#pieces
SIZE = 50

POS = {"black-rook":[[0, 0], [WIDTH-SIZE,0]],
    "black-knight":[[SIZE, 0], [WIDTH-2*SIZE,0]],
    "black-bishop":[[2*SIZE,0],[WIDTH-3*SIZE, 0]],
    "black-king":[[4*SIZE,0]],
    "black-queen":[[3*SIZE,0]],

    "white-rook":[[0, HEIGHT-SIZE], [WIDTH-SIZE,HEIGHT-SIZE]],
    "white-knight":[[SIZE, HEIGHT-SIZE], [WIDTH-2*SIZE,HEIGHT-SIZE]],
    "white-bishop":[[2*SIZE,HEIGHT-SIZE],[WIDTH-3*SIZE, HEIGHT-SIZE]],
    "white-king":[[4*SIZE,HEIGHT-SIZE]],
    "white-queen":[[3*SIZE,HEIGHT-SIZE]],

    "black-pawn":[[0,SIZE],[SIZE, SIZE], [2*SIZE, SIZE], [3*SIZE, SIZE], [4*SIZE, SIZE], [5*SIZE, SIZE], [6*SIZE, SIZE], [7*SIZE, SIZE] ],
    "white-pawn":[[0,HEIGHT-2*SIZE],[SIZE, HEIGHT-2*SIZE], [2*SIZE, HEIGHT-2*SIZE], [3*SIZE, HEIGHT-2*SIZE], [4*SIZE, HEIGHT-2*SIZE], [5*SIZE, HEIGHT-2*SIZE], [6*SIZE, HEIGHT-2*SIZE], [7*SIZE, HEIGHT-2*SIZE] ],
    } 

#knight
KNIGHT = [[[-SIZE, -2*SIZE], [SIZE, -2*SIZE], [-2*SIZE, -SIZE], [2*SIZE, -SIZE], [-SIZE, 2*SIZE], [-2*SIZE, SIZE], [SIZE, 2*SIZE], [2*SIZE, SIZE]]]
#rook
ROOK = []
e = []
for i in range(1, 8):
    e.append([i*SIZE, 0])
ROOK.append(e)
e = []
for i in range(1, 8):
    e.append([-i*SIZE, 0])
ROOK.append(e)
e = []
for i in range(1, 8):
    e.append([0, i*SIZE])
ROOK.append(e)
e = []
for i in range(1, 8):
    e.append([0, -i*SIZE])
ROOK.append(e)
#bishop
BISHOP = []
e = []
for i in range(1, 8):
    e.append([i*SIZE, -i*SIZE])
BISHOP.append(e)
e = []
for i in range(1, 8):
    e.append([-i*SIZE, -i*SIZE])
BISHOP.append(e)
e = []
for i in range(1, 8):
    e.append([-i*SIZE, i*SIZE])
BISHOP.append(e)
e = []
for i in range(1, 8):
    e.append([i*SIZE, i*SIZE])
BISHOP.append(e)
#king
KING  = [[[SIZE, 0], [-SIZE, 0],[0, SIZE], [0, -SIZE],[SIZE, SIZE], [SIZE, -SIZE], [-SIZE, -SIZE],[-SIZE, SIZE]]]



