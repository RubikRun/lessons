from functools import lru_cache

import pygame
from pygame import gfxdraw

# Можеш да пишеш кода си в init(), update() и render().
# Точката (0, 0) е горе вляво. X расте надясно, а Y расте надолу.

# Ширина и височина на прозореца, в пиксели.
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

RADIUS = 8


def init():
    global x, y, dx, dy
    x = 100
    y = 180
    dx = 2
    dy = 2


def update():
    global x, y, dx, dy
    if x <= RADIUS or x >= WINDOW_WIDTH // 2 - RADIUS:
        dx = -dx
    if y <= RADIUS or y >= WINDOW_HEIGHT // 2 - RADIUS:
        dy = -dy
    x = x + dx
    y = y + dy


def render():
    center_x = WINDOW_WIDTH // 2
    center_y = WINDOW_HEIGHT // 2
    drawLine(center_x, 0, center_x, WINDOW_HEIGHT - 1)
    drawLine(0, center_y, WINDOW_WIDTH - 1, center_y)
    reflected_x = WINDOW_WIDTH - x
    reflected_y = WINDOW_HEIGHT - y
    drawCircle(x, y, RADIUS)
    drawCircle(reflected_x, y, RADIUS)
    drawCircle(x, reflected_y, RADIUS)
    drawCircle(reflected_x, reflected_y, RADIUS)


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
        pygame.display.set_caption("Две огледала")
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
