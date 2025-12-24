import pygame
import sys
pygame.init()
WIDTH, HEIGHT = 640, 480
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My first game screen")

WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
rect_x = 200
rect_y = 150
rect_width = 200
rect_height = 100
font = pygame.font.SysFont(None, 36)
text = font.render("Hello Pygame!", True, BLUE)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (rect_x, rect_y, rect_width, rect_height))
    screen.blit(text, (220, 270))
    pygame.display.update()
pygame.quit()
sys.exit()