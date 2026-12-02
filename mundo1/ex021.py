import pygame
pygame.init()
pygame.mixer.init()
pygame.mixer.music.load('nightsFO.mp3')
pygame.mixer.music.play()
pygame.event.wait()

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

