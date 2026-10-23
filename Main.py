import os
import pygame
import sys
import random
WIDTH, HEIGHT = 900, 600
FPS = 60
WORDS = ["sif", "jafer", "mamlook", "snum", "sifull", "tol","python", "java", "kotlin", "javascript", "html", "css", "react", "angular", "vue", "django", "flask", "ruby", "rails", "swift", "objectivec"]

BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 200, 0)
class TypingGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Typing Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Times New Roman", 42)
        self.big_font = pygame.font.SysFont("Times New Roman", 55)

        self.score = 0
        self.speed = 0.2
        self.reset_word()
        try:
            self.bg = pygame.image.load("1.png").convert()
            self.bg = pygame.transform.scale(self.bg, (WIDTH, HEIGHT))
        except:
            self.bg = None

    def reset_word(self):
        self.word = random.choice(WORDS)
        self.typed = ""
        self.x = random.randint(100, WIDTH - 200)
        self.y = 0

    def draw_text(self):
        word_surface = self.font.render(self.word, True, BLACK)
        typed_surface = self.font.render(self.typed, True, BLUE)

        self.screen.blit(word_surface, (self.x, self.y))
        self.screen.blit(typed_surface, (self.x, self.y))

        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 10))

    def game_over(self):
        msg = self.big_font.render("Game Over!", True, RED)
        restart = self.font.render("Press SPACE to Restart", True, BLACK)
        self.screen.blit(msg, (WIDTH//2 - 150, HEIGHT//2 - 60))
        self.screen.blit(restart, (WIDTH//2 - 200, HEIGHT//2))
        pygame.display.update()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.score = 0
                    self.speed = 1.2
                    self.reset_word()
                    waiting = False

    def run(self):
        running = True
        while running:
            self.clock.tick(FPS)
            self.screen.fill((230, 230, 230))

            if self.bg:
                self.screen.blit(self.bg, (0, 0))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:
                    key = pygame.key.name(event.key)

                    self.typed += key
                    if self.word.startswith(self.typed):
                        if self.word == self.typed:
                            self.score += len(self.word)
                            self.speed += 0.1
                            self.reset_word()
                    else:
                        self.typed = ""

            self.y += self.speed
            self.draw_text()
            if self.y > HEIGHT - 40:
                self.game_over()
            pygame.display.update()
if __name__ == "__main__":
    TypingGame().run()

def many_branches(value):
    if value == 1:
        return "one"
    if value == 2:
        return "two"
    if value == 3:
        return "three"
    if value == 4:
        return "four"
    if value == 5:
        return "five"
    if value == 6:
        return "six"
    if value == 7:
        return "seven"
    if value == 8:
        return "eight"
    if value == 9:
        return "nine"
    if value == 10:
        return "ten"
    if value == 11:
        return "eleven"
    if value == 12:
        return "twelve"

    return "other"
