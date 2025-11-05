from Sprite_sheet import Spritesheet
import pygame
import constantes as C
import math 

spritesheet = Spritesheet('static/sprite_sheet_nave.png')
animacion1 = pygame.transform.scale (spritesheet.get_sprite(0, 0, 30, 30), (C.ANCHO_JUG, C.ALTO_JUG))
animacion2 = pygame.transform.scale (spritesheet.get_sprite(0, 30, 30, 30), (C.ANCHO_JUG, C.ALTO_JUG))

class Player(pygame.sprite.Sprite):
    def __init__(self):
        self.prim_image = animacion1
        self.position = pygame.math.Vector2(0, 0)
        self.velocity = pygame.math.Vector2(0, 0)  # Velocidad inicial
        self.acceleration = pygame.math.Vector2(0, 0)  # Aceleración inicial
        self.max_speed = 4.5  # Velocidad máxima
        self.position.x, self.position.y = C.ANCHO_VENTANA/2, C.ALTO_VENTANA/2
        self.mouse_posx, self.mouse_posy = pygame.mouse.get_pos()
        self.angle = math.degrees(math.atan2((self.mouse_posx - self.position.x), self.mouse_posy - self.position.y)) +180
        self.base_image = pygame.transform.rotate(self.prim_image, self.angle)
        self.rect = self.base_image.get_rect()
        

    def choose_sprite(self, frame):
        if frame == 0:
            self.prim_image = animacion1
        elif frame == 1:
            self.prim_image = animacion2

    def draw(self, display):
       display.blit(self.base_image, (self.position.x, self.position.y))
       #pygame.draw.rect(display, (255, 0, 0), self.rect, 2)
       
    def update(self):
            self.rect.x = self.position.x
            self.rect.y = self.position.y
            self.position += self.velocity
            # Limitar la velocidad máxima
            if self.velocity.length() > self.max_speed:
                self.velocity.scale_to_length(self.max_speed)
            self.mouse_posx, self.mouse_posy = pygame.mouse.get_pos()
            self.angle = math.degrees(math.atan2((self.mouse_posx - self.position.x), self.mouse_posy - self.position.y)) +180
            self.girar()
            self.borde()

    def girar(self):
        self.base_image = pygame.transform.rotate(self.prim_image, self.angle)

    def acelerar(self):
        # Calcular la aceleración en la dirección actual
        radianes = math.radians(self.angle - 180)  # Ajustar el ángulo a radianes
        self.acceleration.x = math.sin(radianes)
        self.acceleration.y = math.cos(radianes)

        # Añadir la aceleración a la velocidad
        self.velocity += self.acceleration/2

    def borde(self):
        if self.position.x < 0:
            self.position.x = 0
        if self.position.x > C.ANCHO_VENTANA - C.ANCHO_JUG:
            self.position.x = C.ANCHO_VENTANA - C.ANCHO_JUG
        if self.position.y < 0:
            self.position.y = 0
        if self.position.y > C.ALTO_VENTANA - C.ALTO_JUG:
            self.position.y = C.ALTO_VENTANA - C.ALTO_JUG