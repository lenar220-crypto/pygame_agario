import pygame

width = 800
height = 600

class Grid:
    def __init__(self, color, screen):
        self.x = 0
        self.y = 0

        self.size = 3
        self.color = color
        self.screen = screen

        self.size_between = 250

    def update(self, pos_x, pos_y):
        self.x = -self.size_between+(-pos_x)%self.size_between
        self.y = -self.size_between+(-pos_y)%self.size_between

        print(self.x, self.y)

    def draw(self):
        for x in range(width//self.size_between+2):
            pygame.draw.line(self.screen, self.color, (self.x+x*self.size_between, 0), (self.x+x*self.size_between, height), self.size)

        for y in range(width//self.size_between+2):
            pygame.draw.line(self.screen, self.color, (0, self.y+y*self.size_between), (width, self.y+y*self.size_between), self.size)
