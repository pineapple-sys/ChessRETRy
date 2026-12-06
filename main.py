import pygame as py 
from src.config import *
from src import game


class Piece:
    def __init__(self, pos: list,color: str, name:str):
        self.pos = pos
        self.color = color
        self.name = name
        self.image = py.image.load(f"images/{color}-{name}.png")
        self.image = py.transform.scale(self.image, (SIZE, SIZE))
        self.possible = []
        self.double_pas = False
        
    def drawp(self, screen):
        screen.blit(self.image, self.pos)
    def green(self, screen):
        py.draw.rect(screen, GREEN, (self.pos[0],self.pos[1], SIZE, SIZE))
    def drawpossible(self, screen):
        for move in self.possible:
            py.draw.circle(screen, GREEN, (move[0]+SIZE//2, move[1]+SIZE//2), SIZE//4)
def draw_board(screen):

    for i in range(0, WIDTH, SIZE):
        for j in range(0, HEIGHT, SIZE):

            num_case = (i//SIZE+j//SIZE)
            if num_case%2 == 0:
                py.draw.rect(screen, LIGHT, (i, j, SIZE, SIZE))
            else:
                py.draw.rect(screen, DARK, (i, j, SIZE, SIZE))
            
def main():

    py.init()
    screen = py.display.set_mode((WIDTH, HEIGHT))
    running = True
    partie = game.Jeu()
    partie.start(POS, Piece)
    partie.startCalcul()
    while running:
        for event in py.event.get():
            if event.type == py.QUIT:
                running = False
            if event.type == py.MOUSEBUTTONDOWN and event.button == 1:
                partie.click(event.pos, SIZE)


        screen.fill(BLACK)
        print(partie.enpassant)
        draw_board(screen)
        partie.drawAct(screen)
        partie.drawg(screen)
        partie.drawp(screen)
        py.display.flip()
        
    
    py.quit()

if __name__=="__main__":
    main()
