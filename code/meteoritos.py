import pygame
import constantes as C
from Sprite_sheet import Spritesheet
import random
import math
import textos as T

spritesheet = Spritesheet('static/meteoritos.png')
meteorito_1 = pygame.transform.scale (spritesheet.get_sprite(0, 0, 87, 87), (50, 50))
meteorito_2 = pygame.transform.scale (spritesheet.get_sprite(87, 0, 87, 87), (60, 60))
meteorito_3 = pygame.transform.scale (spritesheet.get_sprite(0, 87, 87, 87), (70, 70))
meteorito_4 = pygame.transform.scale (spritesheet.get_sprite(87, 87, 87, 87), (55, 55))
tierra = pygame.transform.scale (spritesheet.get_sprite(0, 174, 87, 87), (100, 100))
meteorito_5 = pygame.transform.scale (spritesheet.get_sprite(87, 174, 87, 87), (60, 60))

background = pygame.image.load("static/fondo_espacio.png").convert()
background = pygame.transform.scale (background, (C.ANCHO_VENTANA, C.ALTO_VENTANA))

clock = pygame.time.Clock()

meteor_list = [meteorito_1,
               meteorito_2,
               meteorito_3,
               meteorito_4,
               meteorito_5]

class Meteorito(pygame.sprite.Sprite):
    def __init__(self):
        self.images = meteor_list[random.randint(0, 4)]
        self.rect = self.images.get_rect()
        self.pos_x, self.pos_y = self.spawn()
        self.al_reves = False
        self.i = 0
        self.distancia_x = 0
        self.distancia_y = 0

    def dibujar(self, screen):
        self.rect.x = self.pos_x
        self.rect.y = self.pos_y
        screen.blit(self.images, (self.pos_x, self.pos_y))
        #pygame.draw.rect(screen, (255, 0, 0), self.rect, 2)

    def update(self):
        self.movimiento()

    def spawn(self):
        if random.randint(0, 1) == 0:  # Esto es para izquierda y arriba
            if random.randint(0,1) == 0:
                self.pos_x, self.pos_y = random.randint(-5, C.ANCHO_VENTANA), -10 # arriba
            else:
                self.pos_x, self.pos_y = -10, random.randint(-5, C.ALTO_VENTANA) # ixquierda
            self.al_reves = False
        else:
            if random.randint(0,1) == 0:
                self.pos_x, self.pos_y = random.randint(0, C.ANCHO_VENTANA), C.ALTO_VENTANA+10 # abajo
            else:
                self.pos_x, self.pos_y = C.ANCHO_VENTANA+10, random.randint(0, C.ALTO_VENTANA) # derecha
            self.al_reves = True
        return self.pos_x, self.pos_y
        

    def movimiento(self):
        if self.i == 0:
            # Elegir distancias aleatorias
            self.distancia_x = random.randint(1, 6)
            self.distancia_y = random.randint(1, 6)
            self.i = 1

        if not self.al_reves:  # Meteorito moviéndose hacia la derecha y abajo
            self.pos_x += self.distancia_x
            self.pos_y += self.distancia_y
            if self.pos_x > C.ANCHO_VENTANA or self.pos_y > C.ALTO_VENTANA:
                self.pos_x, self.pos_y = self.spawn()
                self.i = 0
                self.images = meteor_list[random.randint(0, 4)]
        else:  # Meteorito moviéndose hacia la izquierda y arriba
            self.pos_x -= self.distancia_x
            self.pos_y -= self.distancia_y
            if self.pos_x < -10 or self.pos_y < -10:
                self.pos_x, self.pos_y = self.spawn()
                self.i = 0
                self.images = meteor_list[random.randint(0, 4)]
class Final():
    def __init__(self, personaje, screen):
        self.running = True
        self.personaje = personaje
        self.screen = screen
        self.tierra_posx, self.tierra_posy = (50, 200)
        self.tierra = tierra
        self.tierra_rect = tierra.get_rect()

    def update(self):
        self.tierra_rect.x = self.tierra_posx
        self.tierra_rect.y = self.tierra_posy
        self.screen.blit(background, (0,0))
        # Dibuja la Tierra
        self.screen.blit(tierra, (self.tierra_posx, self.tierra_posy))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # Comprobar si la barra espaciadora está presionada
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:  # Si está presionada
            self.personaje.acelerar()
        
        if pygame.Rect.colliderect(self.personaje.rect, self.tierra_rect):
            T.mostrar_texto("YOU DID IT", self.screen, (0,0))
            self.running = False

        # Actualiza la nave (sin cambiar el ángulo por el ratón, gracias al flag final_mode)
        self.personaje.update()
        self.personaje.draw(self.screen)
        pygame.display.update()
        clock.tick(60)  # limits FPS to 60