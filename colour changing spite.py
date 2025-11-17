import pygame
def main():
    pygame.init()
    screen_width, screen_height = 400, 300
    screen=pygame.display.set_mode((screen_width, screen_height)) 
    pygame.display.set_caption('Colour Changing Sprite') 
    colors ={'red':pygame.Color('Red'),'green':pygame.Color('Green'),'blue':pygame.Color('Blue'),'yellow':pygame.Color('Yellow'),'white':pygame.Color('White')} 
    current_color =colors['white'] 
    x, y =30 , 50
    sprite_width , sprite_height = 60, 60
    clock = pygame.time.Clock() 
    done = False 
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True 
        pressed = pygame.key.get_pressed() 
        if pressed[pygame. K_LEFT]: x -= 5 
        if pressed[pygame.K_RIGHT]: x += 5 
        if pressed[pygame.K_UP]: y -=5
        if pressed[pygame.K_DOWN]: y +=5 
        x = min(max(0 , x), screen_width - sprite_width)
        y = min(max(0 , y), screen_height - sprite_height)
        if x ==0: current_color = colors['red'] 
        