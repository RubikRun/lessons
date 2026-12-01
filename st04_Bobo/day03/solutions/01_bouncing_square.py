from functools import lru_cache

import pygame
from pygame import gfxdraw

# Можеш да пишеш кода си в init(), update() и render().
# Точката (0, 0) е горе вляво. X расте надясно, а Y расте надолу.

# Ширина и височина на прозореца, в пиксели.
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

SQUARE_SIZE = 20


def init():
    global x, y, dx, dy
    x = 100
    y = 300
    dx = 2
    dy = -2


def update():
    global x, y, dx, dy
    x = x + dx
    y = y + dy

    if x <= 0:
        x = 0
        dx = -dx
    elif x >= WINDOW_WIDTH - SQUARE_SIZE:
        x = WINDOW_WIDTH - SQUARE_SIZE
        dx = -dx

    if y <= 0:
        y = 0
        dy = -dy
    elif y >= WINDOW_HEIGHT - SQUARE_SIZE:
        y = WINDOW_HEIGHT - SQUARE_SIZE
        dy = -dy


def render():
    drawSquare(x, y, SQUARE_SIZE)


# Рисува бял кръг с гладък ръб, център (x, y) и радиус radius пиксела.
def drawCircle(x, y, radius):
    x, y, radius = int(x), int(y), int(radius)
    if radius <= 0:
        return
    if radius > 512:
        # При много голям радиус рисуваме директно, за да пестим памет.
        gfxdraw.aacircle(_screen, x, y, radius, (255, 255, 255))
        gfxdraw.filled_circle(_screen, x, y, radius, (255, 255, 255))
        return
    _screen.blit(_circle_image(radius), (x - radius, y - radius))


# Рисува квадрат с горен ляв ъгъл (x, y) и страна size пиксела.
def drawSquare(x, y, size):
    pygame.draw.rect(_screen, "white", (x, y, size, size))


# Рисува правоъгълник от (x, y) горе вляво, широк sizeX и висок sizeY пиксела.
def drawRectangle(x, y, sizeX, sizeY):
    pygame.draw.rect(_screen, "white", (x, y, sizeX, sizeY))


# Рисува бяла линия от (x1, y1) до (x2, y2) с дебелина по подразбиране 1 пиксел.
def drawLine(x1, y1, x2, y2, thickness=1):
    pygame.draw.line(_screen, "white", (x1, y1), (x2, y2), thickness)


@lru_cache(maxsize=8)
def _circle_image(radius):
    diameter = 2 * radius + 1
    scale = max(2, min(8, 2048 // diameter))
    size = diameter * scale
    image = pygame.Surface((size, size), pygame.SRCALPHA)
    image.fill((255, 255, 255, 0))
    pygame.draw.circle(image, "white", (size // 2, size // 2), radius * scale)
    return pygame.transform.smoothscale(image, (diameter, diameter))


def _run():
    global _screen
    pygame.init()
    try:
        _screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Отскачащ квадрат")
        clock = pygame.time.Clock()
        init()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
            update()
            _screen.fill("black")
            render()
            pygame.display.flip()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    _run()
