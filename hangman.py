import pygame
import sys
import random

WIDTH = 800
HEIGHT = 600
BLACK = (0, 0, 0)

hangman_images = [pygame.image.load(f'hangman{i}.png') for i in range(1, 7)]


class Hangman:
    def __init__(self):
        self.word = random.choice(['READ', 'ALUMINIUM', 'REFERENCE', 'DELETE', 'FRONT', 'BICYCLE', 'GEOMETRY'])
        self.guessed_letters = []
        self.incorrect_guesses = 0
        self.game_over = False

    def draw_hangman(self, screen):
        hangman = hangman_images[min(self.incorrect_guesses, 6)]
        screen.blit(hangman, (WIDTH // 7 - hangman.get_width() // 2, HEIGHT // 7 - hangman.get_height() // 2))

    def draw_guessed_letters(self, screen):
        font = pygame.font.Font(None, 36)
        text_surf = font.render('Guessed Letters: ' ''.join(self.guessed_letters), True, BLACK)
        text_rect = text_surf.get_rect(topleft=(10, 10))
        screen.blit(text_surf, text_rect)

    def draw_word(self, screen):
        font = pygame.font.Font(None, 60)
        text_surf = font.render(self.word, True, BLACK)
        text_rect = text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(text_surf, text_rect)

        guessed_word = ''
        for letter in self.word:
            if letter in self.guessed_letters:
                guessed_word += letter + ' '
            else:
                guessed_word += '_ '
        text_surf = font.render(guessed_word, True, BLACK)
        text_rect = text_surf.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 100))
        screen.blit(text_surf, text_rect)

    def handle_guess(self, guess):
        if guess in self.guessed_letters:
            print('You have already guessed this letter.')
        elif guess not in self.word:
            print('Incorrect guess.')
            self.incorrect_guesses += 1
        else:
            print('Correct guess!')

            self.guessed_letters.append(guess)

        if self.incorrect_guesses == 6:
            print('Game over. The word was ', self.word + '.')
            self.game_over = True
        elif '_' not in [letter for letter in self.word if letter not in self.guessed_letters]:
            print('Congratulations! You guessed the word.')
            self.game_over = True


class Letter:
    def __init__(self, text, width, height, pos, elevation):
        self.text = text
        self.pressed = False
        self.elevation = elevation
        self.change_elevation = elevation
        self.orignial_ypos = pos[1]
        self.top_rect = pygame.Rect(pos, (width, height))
        self.top_color = '#505480'

        self.bottom_rect = pygame.Rect(pos, (width, elevation))
        self.bottom_color = '#111b2b'

        self.text_surf = pygame.font.Font(None, 30).render(text, True, '#f2f0f0')
        self.text_rect = self.text_surf.get_rect(center=self.top_rect.center)

    def button_letters(self, screen):
        self.top_rect.y = self.orignial_ypos - self.change_elevation
        self.text_rect.center = self.top_rect.center

        self.bottom_rect.midtop = self.top_rect.midtop
        pygame.draw.rect(screen, self.bottom_color, self.bottom_rect, border_radius=8)

        pygame.draw.rect(screen, self.top_color, self.top_rect, border_radius=8)
        screen.blit(self.text_surf, self.text_rect)
        returned_value = self.mouse_position()
        return returned_value

    def mouse_position(self):
        mouse_pos = pygame.mouse.get_pos()
        if self.top_rect.collidepoint(mouse_pos):
            self.top_color = '#d3dbdb'
            if pygame.mouse.get_pressed()[0]:

                self.change_elevation = 0
                self.pressed = True
                return (self.text)
            else:
                self.change_elevation = self.elevation
                if self.pressed == True:
                    print("")
                    self.pressed = False
        else:
            self.change_elevation = self.elevation
            self.top_color = '#505480'


pygame.init()
screen = pygame.display.set_mode((1000, 800))
screen.fill("White")
image = pygame.image.load('background.png')

x = 300
y = 200
pygame.display.set_caption("Hangman game")
clock = pygame.time.Clock()

lettersq = Letter('Q', 50, 50, (100, 550), 6)
lettersw = Letter('W', 50, 50, (160, 550), 6)
letterse = Letter('E', 50, 50, (220, 550), 6)
lettersr = Letter('R', 50, 50, (280, 550), 6)
letterst = Letter('T', 50, 50, (340, 550), 6)
lettersy = Letter('Y', 50, 50, (400, 550), 6)
lettersu = Letter('U', 50, 50, (460, 550), 6)
lettersi = Letter('I', 50, 50, (520, 550), 6)
letterso = Letter('O', 50, 50, (580, 550), 6)
lettersp = Letter('P', 50, 50, (640, 550), 6)
lettersa = Letter('A', 50, 50, (113, 620), 6)
letters_s = Letter('S', 50, 50, (173, 620), 6)
lettersd = Letter('D', 50, 50, (233, 620), 6)
lettersf = Letter('F', 50, 50, (293, 620), 6)
lettersg = Letter('G', 50, 50, (353, 620), 6)
lettersh = Letter('H', 50, 50, (413, 620), 6)
lettersj = Letter('J', 50, 50, (473, 620), 6)
lettersk = Letter('K', 50, 50, (533, 620), 6)
lettersl = Letter('L', 50, 50, (593, 620), 6)
lettersz = Letter('Z', 50, 50, (128, 690), 6)
lettersx = Letter('X', 50, 50, (188, 690), 6)
lettersc = Letter('C', 50, 50, (248, 690), 6)
lettersv = Letter('V', 50, 50, (308, 690), 6)
lettersb = Letter('B', 50, 50, (368, 690), 6)
lettersn = Letter('N', 50, 50, (428, 690), 6)
lettersm = Letter('M', 50, 50, (488, 690), 6)

hangman = Hangman()
while True:
    while not hangman.game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        screen.blit(image, (0, 0))
        value1 = lettersq.button_letters(screen)
        lettersw.button_letters(screen)
        letterse.button_letters(screen)
        lettersr.button_letters(screen)
        letterst.button_letters(screen)
        lettersy.button_letters(screen)
        lettersu.button_letters(screen)
        lettersi.button_letters(screen)
        letterso.button_letters(screen)
        lettersp.button_letters(screen)
        lettersa.button_letters(screen)
        letters_s.button_letters(screen)
        lettersd.button_letters(screen)
        lettersf.button_letters(screen)
        lettersg.button_letters(screen)
        lettersh.button_letters(screen)
        lettersj.button_letters(screen)
        lettersk.button_letters(screen)
        lettersl.button_letters(screen)
        lettersz.button_letters(screen)
        lettersx.button_letters(screen)
        lettersc.button_letters(screen)
        lettersv.button_letters(screen)
        lettersb.button_letters(screen)
        lettersn.button_letters(screen)
        lettersm.button_letters(screen)

        hangman.draw_hangman(screen)
        hangman.draw_guessed_letters(screen)
        hangman.draw_word(screen)

        pygame.display.update()
        clock.tick(10)