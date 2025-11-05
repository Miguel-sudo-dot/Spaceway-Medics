import pygame
import constantes as C
import sys

imagen = pygame.image.load("static/pantalla_inicio.png").convert()
imagen = pygame.transform.scale(imagen, (C.ANCHO_VENTANA, C.ALTO_VENTANA))
pixel_font = pygame.font.Font("static/fuente_pixel2.otf", 80)
pixel_font2 = pygame.font.Font("static/fuente_pixel.otf", 75)

class Button():
    def __init__(self, image, pos, text_input, font, base_color, hovering_color):
        self.image = image
        self.x_pos = pos[0]
        self.y_pos = pos[1]
        self.font = font
        self.base_color, self.hovering_color = base_color, hovering_color
        self.text_input = text_input
        self.text = self.font.render(self.text_input, True, self.base_color)
        if self.image is None:
            self.image = self.text
        self.rect = self.image.get_rect(center=(self.x_pos, self.y_pos))
        self.text_rect = self.text.get_rect(center=(self.x_pos, self.y_pos))

    def update(self, screen):
        if self.image is not None:
            screen.blit(self.image, self.rect)
        screen.blit(self.text, self.text_rect)

    def checkForInput(self, position):
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            return True
        return False
    
    def changeColor(self, position):
        if position[0] in range(self.rect.left, self.rect.right) and position[1] in range(self.rect.top, self.rect.bottom):
            self.text = self.font.render(self.text_input, True, self.hovering_color)
        else:
            self.text = self.font.render(self.text_input, True, self.base_color)


def main_menu(screen):
    run = True

    while run:
        screen.blit(imagen, (0, 0))

        MENU_MOUSE_POS = pygame.mouse.get_pos()

        MENU_TEXT = pixel_font.render("SPACEWAY MEDICS", True, (182, 143, 64))
        MENU_RECT = MENU_TEXT.get_rect(center=(C.ANCHO_VENTANA/2, 100))

        PLAY_BUTTON = Button(image=None, pos=(C.ANCHO_VENTANA/2, 300), 
                             text_input="PLAY", font=pixel_font2, base_color="#00b896", hovering_color="white")
        QUIT_BUTTON = Button(image=None, pos=(C.ANCHO_VENTANA/2, 500), 
                             text_input="QUIT", font=pixel_font2, base_color="#00b896", hovering_color="red")

        screen.blit(MENU_TEXT, MENU_RECT)

        for button in [PLAY_BUTTON, QUIT_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(screen)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    run = False
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit()
        pygame.display.update()
