import pygame
import multiprocessing
import os
from sys import exit

from SandParticle import SandParticle

#Simulator variables
SIMULATOR_WIDTH = 600
SIMULATOR_HEIGHT = 200
SIMULATOR_SIZE = (SIMULATOR_WIDTH, SIMULATOR_HEIGHT)
SIMULATION_A_POSITION = (210, 200)
SIMULATION_B_POSITION = (SIMULATION_A_POSITION[0] + SIMULATOR_WIDTH, SIMULATION_A_POSITION[1])

def draw_window(simulation_number, position):
    clock = pygame.time.Clock()
    os.environ['SDL_VIDEO_WINDOW_POS'] = f"{position[0]},{position[1]}"
    pygame.init()
    pygame.display.set_caption(f"Simulation {simulation_number}")
    window = pygame.display.set_mode(SIMULATOR_SIZE)
    
    particles = []

    # Need a loop to keep the Simulator open
    while True: #Simulator loop
        window.fill((11, 9, 20)) # Fill the window with a color (RGB) to clear it before drawing new elements

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                print("Simulation stoped")
                exit()

        if pygame.mouse.get_pressed()[0]:
            x, y = pygame.mouse.get_pos()
            particles.append(SandParticle(x, y))

        # Correto — atualiza 2x, desenha 1x:
        for _ in range(2):
            for particle in particles:
                particle.update(floor=SIMULATOR_HEIGHT, particles=particles)

        for particle in particles:
            particle.draw(window)

        pygame.display.update()
        clock.tick(60) #60 fps

if __name__ == "__main__":
    display1 = multiprocessing.Process(target=draw_window, args=("A", SIMULATION_A_POSITION))
    display1.start()

    display2 = multiprocessing.Process(target=draw_window, args=("B", SIMULATION_B_POSITION))
    display2.start()