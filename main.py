#Codigo para crear un juego sencillo en Python usando Pygame
#El juego consiste en mover un cuadrado rojo con las teclas de flecha
import pygame
import sys  
from pygame.locals import *
# Inicializar Pygame
pygame.init()
# Configurar la pantalla
ANCHO = 600
ALTO = 400
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Juego Sencillo")
# Colores
ROJO = (255, 0, 0)

# Posicion inicial del cuadrado
x = ANCHO // 2
y = ALTO // 2
velocidad = 5
# Bucle principal del juego
while True:
    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            sys.exit()
    # Obtener las teclas presionadas
    teclas = pygame.key.get_pressed()
    if teclas[K_LEFT]:
        x -= velocidad
    if teclas[K_RIGHT]:
        x += velocidad
    if teclas[K_UP]:
        y -= velocidad
    if teclas[K_DOWN]:
        y += velocidad
    # Rellenar la pantalla con color negro
    pantalla.fill((0, 0, 0))
    # Dibujar el cuadrado rojo
    pygame.draw.rect(pantalla, ROJO, (x, y, 50, 50))
    # Actualizar la pantalla
    pygame.display.flip()
    # Controlar la velocidad de fotogramas
    pygame.time.Clock().tick(30)
    