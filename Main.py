import pygame
import sys
import random

def new_word():
    global word_x, word_y, text, chosen_word, press_word, speed
    word_x = random.randint(100, 500)
    word_y = 0
    chosen_word = random.choice(llist)
    press_word = ''
    speed = 0.1
    text = font.render(chosen_word, True, black)

pygame.init()

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
black = (0, 0, 0)

speed = 0.1
point = 0
press_word = ''
x = 900
y = 600
llist = ["sif", "jafer", "mamlook", "snum", "sifull", "tol"]

font = pygame.font.SysFont('Times New Roman', 45)
text1 = font.render('Hit space to restart the game', True, red)

window = pygame.display.set_mode((x, y))
pygame.display.set_caption("Typing Game")

try:
    logo = pygame.image.load('png.png')
    pygame.display.set_icon(logo)
    
    background1 = pygame.image.load('1.png')
    background2 = pygame.image.load('py2.jpg')
    background3 = pygame.image.load('py4.jpg')
    background4 = pygame.image.load('py5.jpg')

    # Attempt to load cloud.png, handle error if not found
    cloud = pygame.image.load('py2.jpg')
except pygame.error as e:
    print(f"Error loading image: {e}")
    cloud = None  # Set cloud to None if not found

new_word()

while True:
    if point >= 100:
        window.blit(background4, (0, 0))
    elif point >= 50:
        window.blit(background3, (0, 0))
    elif point >= 30:
        window.blit(background2, (0, 0))
    else:
        window.blit(background1, (0, 0))

    # Only blit the cloud if it exists
    if cloud:
        window.blit(cloud, (word_x, word_y))
        
    window.blit(text, (word_x, word_y))
    word_y += speed

    word_caption = font.render(f"{chosen_word}", True, black)
    window.blit(word_caption, (10, 50))
    point_caption = font.render(f"Score: {point}", True, black)
    window.blit(point_caption, (10, 5))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            press_word += pygame.key.name(event.key)
            if chosen_word.startswith(press_word.lower()):
                text = font.render(press_word, True, blue)
                if chosen_word == press_word.lower():
                    point += len(chosen_word)
                    new_word()
            else:
                text = font.render(press_word, True, red)
                press_word = ''

    if word_y >= y - 5:
        window.blit(text1, (100, 260))
        event = pygame.event.wait()
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_space:
            point = 0
            speed = 0.1
            new_word()

    pygame.display.update()
