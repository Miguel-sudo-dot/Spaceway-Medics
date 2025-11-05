import pygame
import constantes as C
import sys
from Sprite_sheet import Spritesheet

imagen = pygame.image.load("static/pantalla_inicio.png").convert()
imagen = pygame.transform.scale(imagen, (C.ANCHO_VENTANA, C.ALTO_VENTANA))
pixel_font = pygame.font.Font("static/fuente_pixel2.otf", 100)

def mostrar_texto(texto, screen, pos):
    screen.blit(imagen, pos)
    fuente = pixel_font
    mensaje = fuente.render(texto, True, "red")
    screen.blit(mensaje, (C.ANCHO_VENTANA//2 - mensaje.get_width() // 2, C.ALTO_VENTANA // 2 - mensaje.get_height() // 2))
    pygame.display.flip()
    pygame.time.wait(2000)


def efecto_texto(screen, textos):
    clock = pygame.time.Clock()
    offset = 0               # Desplazamiento vertical común para todas las frases
    line_spacing = 80        # Espacio vertical entre cada línea (ajusta según necesites)

    # Posiciones verticales iniciales de cada frase;
    # la primera empieza justo debajo de la pantalla para que se vaya viendo completa a medida que entra
    initial_positions = [C.ALTO_VENTANA + i * line_spacing for i in range(len(textos))]

    running = True
    while running:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Dibujar el fondo
        screen.blit(imagen, (0, 0))
        
        # Para cada línea, calcular la posición con el offset global
        for i, texto in enumerate(textos):
            # La posición real en Y será la inicial más el desplazamiento
            y = initial_positions[i] + offset
            
            # Solo se dibuja si está dentro de la pantalla (con un margen)
            if -100 < y < C.ALTO_VENTANA + 100:
                # Calcular una escala lineal:
                # Cuando y es igual a C.ALTO_VENTANA (abajo) la escala será 1.0,
                # y cuando se acerca a la parte superior (y=0) la escala tiende a 0.4.
                scale = 0.2 + 0.6 * (y / C.ALTO_VENTANA)
                font_size = max(int(120 * scale), 1)
                fuente = pygame.font.SysFont(None, font_size)
                texto_renderizado = fuente.render(texto, True, (255, 255, 0))
                x = C.ANCHO_VENTANA // 2 - texto_renderizado.get_width() // 2
                screen.blit(texto_renderizado, (x, y))
        
        pygame.display.flip()
        offset -= 1  # Velocidad de desplazamiento (ajusta este valor para mayor o menor velocidad)

        # Condición de final: si la última línea ha salido completamente por encima
        if initial_positions[-1] + offset < -100:
            running = False

        clock.tick(60)