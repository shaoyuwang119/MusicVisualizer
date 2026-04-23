import numpy as np
import sounddevice as sd
import colorsys
import pygame
import sys

WIDTH, HEIGHT = 800, 500
BARS = 32

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

audio_data = np.zeros(2048)

def callback(indata, frames, time, status):
    global audio_data
    audio_data = indata[:, 0]

stream = sd.InputStream(callback=callback, channels=2)
stream.start()

smoothed = np.zeros(BARS)

running = True
while running:
    screen.fill((0,0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    fft = np.abs(np.fft.rfft(audio_data))[1:1+BARS]
    #fft = fft / (np.max(fft) + 1e-6)
    fft = fft / 30

    smoothed = smoothed * 0.7 + fft * 0.2

    bar_width = WIDTH // BARS

    for i in range(BARS):
        height = int(smoothed[i] * HEIGHT)
        color = pygame.Color(0,0,0)
        color.hsla = (i*(200/BARS), 50, 50, 100)
        pygame.draw.rect(screen, color, (i*bar_width, HEIGHT-height, bar_width-2, height))

    pygame.display.flip()
    clock.tick(60)

stream.stop()    
pygame.quit()
sys.exit()