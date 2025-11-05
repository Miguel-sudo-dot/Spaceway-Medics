import pygame
import constantes as C
pygame.init()
screen = pygame.display.set_mode((C.ANCHO_VENTANA, C.ALTO_VENTANA))
from player import Player
import textos as T
from meteoritos import Meteorito
from meteoritos import Final
import menu as M

# pygame setup
clock = pygame.time.Clock()
pygame.display.set_caption("Spaceway Medics")
frases = [
        "In space battle...",
        "A captain fought.",
        "He won, but...",
        "He was seriously injured",
        "And here is your job...",
        "You have to save the captain!",
        "But be alert...",
        "There are lots of dangers",
        "You will have to do it", 
        "in 2 min",
        "If not,", 
        "the captain",
        "will PERISH",
        " ",
        "PRESS SPACE TO ACCELERATE",
        "AND THE MOUSE TO SPIN",
        "GOOD LUCK!!"]

#cargar sonido
laser_sound = pygame.mixer.Sound("static/sonido/laser.mp3")
explosion_sound = pygame.mixer.Sound("static/sonido/explosion.mp3")
aplausos_sound = pygame.mixer.Sound("static/sonido/aplausos.mp3")
pygame.mixer.music.load("static/sonido/fondo.mp3")
pygame.mixer.music.set_volume(0.9)
pygame.mixer.music.play(loops = -1)

def draw_text(surface, text, size, x, y):
    font = pygame.font.SysFont("serif", size)
    text_surface = font.render(text, True, C.ROJO)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surface.blit(text_surface, text_rect)

def game_loop(screen):
    running = True

    # Variables
    reloj = 0
    segundo = 0
    minuto = 0
    frame = 0
    next_frame = 50
    hora = f"{minuto}:{segundo}"

    # Cargar imagen de fondo
    background = pygame.image.load("static/fondo_espacio.png").convert()
    background = pygame.transform.scale (background, (C.ANCHO_VENTANA, C.ALTO_VENTANA))
    # Cargar icono
    """icono = pygame.image.load("cosas/nave.ico")
    pygame.display.set_icon(icono)"""

    # Cargar sprites
    personaje = Player()
    meteorito = Meteorito()
    meteorito2 = Meteorito()
    final = Final(personaje, screen)

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Comprobar si la barra espaciadora está presionada
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:  # Si está presionada
            personaje.acelerar()

        # Actualizar
        personaje.update()
        meteorito.update()
        if minuto == 1:
            meteorito2.update()
        hora = f"Time {minuto}:{segundo}"

        # Animaciones
        if reloj > next_frame:
            frame += 1
            next_frame += 50
            if frame > 1:
                frame = 0
            personaje.choose_sprite(frame)

        if pygame.Rect.colliderect(personaje.rect, meteorito.rect):
            explosion_sound.play()
            T.mostrar_texto("GAME OVER", screen, (0,0))
            running = False
        
        if minuto == 2:
            final.running = True
            while final.running:
                final.update()
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT or (evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN):
                        final.running = False
            aplausos_sound.play()
            running = False

        # fill the screen with a color to wipe away anything from last frame
        screen.blit(background, (0,0))

        # RENDER YOUR GAME HERE
        personaje.draw(screen)
        meteorito.dibujar(screen)
        if minuto == 1:
            meteorito2.dibujar(screen)
        # Reloj
        draw_text(screen, hora, 30, C.ANCHO_VENTANA-60, 0+30)

        # flip() the display to put your work on screen
        pygame.display.flip()

        reloj += 1
        if reloj % 60 == 0:
            segundo += 1
        if segundo == 60:
            minuto += 1
            segundo = 0
        clock.tick(60)  # limits FPS to 60
        

def main():
    i = 0
    """Controla el flujo del menú y del juego."""
    while True:
        M.main_menu(screen)
        if i == 0:
            T.efecto_texto(screen, frases)  # Mostrar las frases iniciales del juego
            i = 1
        game_loop(screen)  # Iniciar el juego principal
        
main()