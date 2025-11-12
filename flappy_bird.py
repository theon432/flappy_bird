import pygame

from random import *
from time import *
pygame.init()
pygame.mixer.init()

back = (5,0,10)
BLACK = (0,0,0)
YELLOW  = (255,255,0)
DARK_BLUE  = (0,0,100)
BLUE  = (80,80,255)
GREEN = (0,255,0)
L_GREEN = (200,255,200)
L_RED = (255,100,100)
RED = (255,0,0)
WHITE = (255,255,255)

#РАЗМЕР эКРАНА
HEIGHT = 500
WIDTH = 500

#НАЧАЛЬНАЯ СКОРОСТЬ
x_momentum = 3
y_momentum = 2

#НАЧАЛЬНЫЕ НАПРАВЛЕНИЯ

#ОСНОВНЫЕ ОБЪЕКТЫ
window = pygame.display.set_mode((WIDTH,HEIGHT))
window.fill((back))
pygame.display.set_caption('flappy bird')
clock = pygame.time.Clock()

class Area():
        def __init__(self, x=0, y=0, width=10, height=10, color=None):
            """ область: прямоугольник в нужном месте и нужного цвета """
            #запоминаем прямоугольник:
            self.rect = pygame.Rect(x, y, width, height)
            #цвет заливки - или переданный параметр, или общий цвет фона
            self.fill_color = back
            if color:
                self.fill_color = color
        def color(self, n_color):
            self.fill_color = n_color
        def fill(self):
            pygame.draw.rect(window, self.fill_color, self.rect)
        def collide_point(self, x, y):
            return self.rect.collidepoint(x, y)
        def collide_rect(self, rect):
            return self.rect.colliderect(rect)

class Picture(Area):
    def __init__(self, file_name, x=0, y=0, width=10, height=10, x_momentum = 0, y_momentum = 0, purpose = None):
        Area.__init__(self,x=x,y=y,width=width,height=height,color=None)
        self.image = pygame.image.load(file_name)
        self.x_momentum = x_momentum
        self.y_momentum = y_momentum
        self.purpose = purpose

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Label(Area):
    def set_text(self,text,f_size=12,t_color=BLACK, bold = True):
        self.text = text
        self.image = pygame.font.SysFont('msgothic', f_size, True).render(text, True, t_color)
    def draw(self, shift_x=0, shift_y=0):
        self.fill()
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

def clear_list(given_list):
    for i in range(len(given_list)):
        given_list[0].fill()
        given_list[0] = None
        given_list.remove(given_list[0])


#ОБЪЕКТЫ
bird= Picture('bird.png', 20, 200, 34, 27)
lvl_counter = Label(WIDTH/2,0+50,45,40,back)
lvl_counter.set_text('1', 40, WHITE)
lvl_counter.fill()
lvl_counter.draw()
ground = Picture('ground.png', 0, -200 , 1534, 830)


fall = 0
pipe_recall = 0
gameover = False
pipes = []
spawn_rate = 200
score = 2
while not gameover:
    ground.fill()
    ground.draw( )
    # bird.fill()
    lvl_counter.fill()
    #ПРОВЕРКА СОБЫТИЙ
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            gameover = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_e:
                fall = -3
    

    pipe_recall += 1
    if pipe_recall > spawn_rate:
        pipe_recall = 0
        p_height = randint(100,HEIGHT-100)
        pipe_1 = Picture('pipe_d.png', WIDTH, p_height, 69, 500)
        pipe_2 = Picture('pipe_u.png', WIDTH, p_height - 610 , 69, 500)
        pipes.append(pipe_1)
        pipes.append(pipe_2)
        spawn_rate -= 1.5
    
    lvl_counter.draw()

    for pipe in pipes: 
        pipe.rect.x -= 2
        pipe.draw()
        if pipe.collide_rect(bird.rect):
            gameover = True
        if pipe.rect.x + 68  < 0:
            pipes.remove(pipe)
            pipe = None
            score += 1
            lvl_counter.set_text(str(int(score/2)), 40, WHITE)
    

    bird.rect.y += fall
    if bird.rect.y + 27 > HEIGHT - 20:
        bird.rect.y = HEIGHT + -45
        fall = 0
    if bird.rect.y < 0:
        bird.rect.y = 5
        fall = 0
    ground.rect.x -=1
    if ground.rect.x + 1534 < WIDTH:
        ground.rect.x = 0 

    fall += 0.1
    bird.draw()
    pygame.display.update()
    clock.tick(100)








