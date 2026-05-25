import pygame
from random import choice
from sand_colors import get_sand_color

CELL_SIZE = 4  # tamanho de cada célula em pixels

class SandParticle:
    def __init__(self, x, y):
        # posição em células, não pixels
        self.x = x // CELL_SIZE
        self.y = y // CELL_SIZE
        self.size = CELL_SIZE
        self.color = get_sand_color()

    def update(self, floor, particles):
        floor_cell = floor // CELL_SIZE  # converte chão pra células

        # monta um conjunto de posições ocupadas — busca O(1)
        ocupadas = {(p.x, p.y) for p in particles if p != self}

        abaixo    = (self.x,     self.y + 1)
        diag_esq  = (self.x - 1, self.y + 1)
        diag_dir  = (self.x + 1, self.y + 1)

        # 1. tem espaço abaixo e não chegou no chão?
        if abaixo not in ocupadas and self.y + 1 < floor_cell:
            self.y += 1

        # 2. tenta diagonal
        elif self.y + 1 < floor_cell:
            esq_livre = diag_esq not in ocupadas
            dir_livre = diag_dir not in ocupadas

            if esq_livre and dir_livre:
                self.x += choice([-1, 1])
                self.y += 1
            elif esq_livre:
                self.x -= 1
                self.y += 1
            elif dir_livre:
                self.x += 1
                self.y += 1
            # senão: fica parada

    def draw(self, surface):
        # converte célula de volta pra pixels na hora de desenhar
        pygame.draw.rect(
            surface,
            self.color,
            (self.x * CELL_SIZE, self.y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        )