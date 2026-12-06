import main
from src.config import *
class Jeu:
    def __init__(self):
        self.white = []
        self.black = []
        self.Turn = self.white
        self.white_checked = False
        self.black_checked = False
        self.active = []
        #Liste contenant la derniere piece ayant réalisé un double pas
        self.enpassant = []
        

    def start(self, POS, other):
        for elem in POS:
            
            for pos in POS[elem]:
                piece = other(pos,elem[:5], elem[6:])
                if piece.color == "white":
                    self.white.append(piece)
                else:
                    self.black.append(piece)
    def startCalcul(self):
        ...
        #calcul de tous les deplacements possible de chaque piece au depart
        #dictionnaire mit a jour apres chaque deplacement
        #MEILLEUR IDEE:
        #stocker les moves possibles de chaque piece dans la piece elle meme
        alliés = [i.pos for i in self.Turn]
        if self.Turn == self.white:
            player_color = "white"
            ennemi = [i.pos for i in self.black]
        else:
            player_color = "black"
            ennemi = [i.pos for i in self.white]

        for piece in self.Turn:
            piece.possible = []
            if piece.name == "knight":
                for ensemble in KNIGHT:
                    for move in ensemble:
                        newpos = [piece.pos[0] + move[0], piece.pos[1]+move[1]]
                        if newpos not in alliés:
                            piece.possible.append(newpos)
            if piece.name == "rook":
                for ensemble in ROOK:
                    for move in ensemble:
                        newpos = [piece.pos[0] + move[0], piece.pos[1]+move[1]]
                        if newpos in alliés:
                            break
                        if newpos in ennemi:
                            piece.possible.append(newpos)
                            break
                        piece.possible.append(newpos)
            if piece.name == "pawn":
                enpassant1 = [piece.pos[0]-SIZE, piece.pos[1]]
                enpassant2 = [piece.pos[0]+SIZE, piece.pos[1]]
                if piece.color == "white":
                    pos1 = [piece.pos[0], piece.pos[1]-SIZE]
                    pos2 = [piece.pos[0], piece.pos[1] - 2*SIZE]
                    pos3 = [piece.pos[0]-SIZE, piece.pos[1]-SIZE]
                    pos4 = [piece.pos[0]+SIZE, piece.pos[1]-SIZE]
                    

                else:
                    pos1 = [piece.pos[0], piece.pos[1]+SIZE]
                    pos2 = [piece.pos[0], piece.pos[1] + 2*SIZE]
                    pos3 = [piece.pos[0]-SIZE, piece.pos[1]+SIZE]
                    pos4 = [piece.pos[0]+SIZE, piece.pos[1]+SIZE]
                    
                    
                if self.enpassant == enpassant1:
                    piece.possible.append(pos3)
                if self.enpassant == enpassant2:
                    piece.possible.append(pos4)
                if pos1 not in alliés and pos1 not in ennemi:
                    piece.possible.append(pos1)
                    if not piece.double_pas and pos2 not in alliés and pos2 not in ennemi:
                        piece.possible.append(pos2)
                if pos3 in ennemi:
                    piece.possible.append(pos3)
                if pos4 in ennemi:
                    piece.possible.append(pos4)
            if piece.name == "bishop":
                for ensemble in BISHOP:
                    for move in ensemble:
                        newpos = [piece.pos[0] + move[0], piece.pos[1]+move[1]]
                        if newpos in alliés:
                            break
                        if newpos in ennemi:
                            piece.possible.append(newpos)
                            break
                        piece.possible.append(newpos)
            if piece.name == "queen":
                for ensemble in BISHOP:
                    for move in ensemble:
                        newpos = [piece.pos[0] + move[0], piece.pos[1]+move[1]]
                        if newpos in alliés:
                            break
                        if newpos in ennemi:
                            piece.possible.append(newpos)
                            break
                        piece.possible.append(newpos)
                for ensemble in ROOK:
                    for move in ensemble:
                        newpos = [piece.pos[0] + move[0], piece.pos[1]+move[1]]
                        if newpos in alliés:
                            break
                        if newpos in ennemi:
                            piece.possible.append(newpos)
                            break
                        piece.possible.append(newpos)
            if piece.name == "king":
                for ensemble in KING:
                    for move in ensemble:
                        newpos = [piece.pos[0] + move[0], piece.pos[1]+move[1]]
                        if newpos not in alliés:
                            piece.possible.append(newpos)
    def click(self, mpos, SIZE):
        if self.Turn == self.white:
            print("white")
        else:
            print("black")
        coord = [(mpos[0]//SIZE)*SIZE, (mpos[1]//SIZE)*SIZE]
        
        alliés = [i.pos for i in self.Turn]
        if self.Turn == self.white:
            ennemi = [i.pos for i in self.black]
        else:
            ennemi = [i.pos for i in self.white]
        if coord in alliés:
            for piece in self.Turn:
                if piece.pos == coord:
                    if self.active != coord:
                        self.active = coord
                    else:
                        self.active = []
        else:
            if self.active:
                active_piece = None
                
                for piece in self.Turn:
                    if piece.pos == self.active:
                        active_piece = piece

                if active_piece != None:
                    for move in active_piece.possible:
                        if coord == move:
                            if active_piece.name == "pawn" and not active_piece.double_pas:
                                active_piece.double_pas= True
                            if active_piece.color == "white":
                                if coord == [active_piece.pos[0], active_piece.pos[1]-2*SIZE]:
                                    self.enpassant = coord
                                elif self.enpassant == [coord[0], coord[1]+SIZE]:
                                    for piece in self.black:
                                        if piece.pos == self.enpassant:
                                            self.black.remove(piece)
                                else:
                                    self.enpassant = []
                            if active_piece.color == "black":
                                if coord == [active_piece.pos[0], active_piece.pos[1]+2*SIZE]:
                                    self.enpassant = coord
                                elif self.enpassant == [coord[0], coord[1]-SIZE]:
                                    for piece in self.white:
                                        if piece.pos == self.enpassant:
                                            self.white.remove(piece)
                                else:
                                    self.enpassant = []
                            active_piece.pos = coord
                            if coord in ennemi:
                                if self.Turn == self.white:
                                    vs = self.black
                                else:
                                    vs = self.white
                                for piece in vs:
                                    if piece.pos == coord:
                                        vs.remove(piece)
                                           
                            if self.Turn == self.black:
                                self.Turn = self.white
                            else:
                                self.Turn = self.black
                            self.active = []
                            self.startCalcul()
                            
                            break
    

    def drawg(self, screen):
        for piece in self.white:
            piece.drawp(screen)
        for piece in self.black:
            piece.drawp(screen)
    def drawAct(self, screen):
        if self.active:
            for piece in self.Turn:
                if piece.pos == self.active:
                    piece.green(screen)
    def drawp(self, screen):
        for piece in self.Turn:
            if self.active == piece.pos:
                piece.drawpossible(screen)
    
            
