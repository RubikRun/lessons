from functools import lru_cache
from math import atan2, ceil, cos, floor, sin
import pygame
from pygame import gfxdraw



WINDOW_WIDTH = 600
WINDOW_HEIGHT = 600

PIVOT_X = WINDOW_WIDTH // 2
PIVOT_Y = WINDOW_HEIGHT // 2
ROD_LENGTH = 240
BALL_RADIUS = 18

START_ANGLE = -1.0












def init():
    global angle, speed

    angle = START_ANGLE
    speed = 0.0


def update():
    global angle, speed

    speed += -0.0028 * sin(angle)
    speed *= 0.9963
    angle += speed

    if abs(angle) < 0.002 and abs(speed) < 0.00015:
        angle = 0.0
        speed = 0.0

def render():
    ball_x = PIVOT_X + ROD_LENGTH * sin(angle)
    ball_y = PIVOT_Y + ROD_LENGTH * cos(angle)

    drawLine(PIVOT_X - 50, PIVOT_Y, PIVOT_X + 50, PIVOT_Y, 3)
    drawLine(PIVOT_X, PIVOT_Y, ball_x, ball_y, 2)
    drawCircle(PIVOT_X, PIVOT_Y, 5)
    drawCircle(ball_x, ball_y, BALL_RADIUS)











# Помощни функции за рисуване.

# Рисува бял кръг с гладък ръб, център (x, y) и радиус radius пиксела.
def drawCircle(x, y, radius):
    radius = int(radius)
    if radius <= 0:
        return
    center_x, center_y = round(x), round(y)
    if radius > 512:
        # При много голям радиус рисуваме директно, за да пестим памет.
        gfxdraw.aacircle(_screen, center_x, center_y, radius, (255, 255, 255))
        gfxdraw.filled_circle(_screen, center_x, center_y, radius, (255, 255, 255))
        return

    # При уголемения кръг запазваме и дробната част на координатите.
    scale = max(2, min(8, 2048 // (2 * radius + 1)))
    offset_x = round((x - center_x) * scale)
    offset_y = round((y - center_y) * scale)
    image = _circle_image(radius, scale, offset_x, offset_y)
    _screen.blit(image, (center_x - radius, center_y - radius))


# Рисува бяла линия с гладки ръбове, включително при дебелина над 1 пиксел.
def drawLine(x1, y1, x2, y2, thickness=1):
    # Рисуваме при 8 пъти по-висока резолюция и смаляваме до размера на линията.
    scale = 8
    left = floor(min(x1, x2)) - thickness
    top = floor(min(y1, y2)) - thickness
    width = ceil(max(x1, x2)) - left + thickness + 1
    height = ceil(max(y1, y2)) - top + thickness + 1

    image = pygame.Surface((width * scale, height * scale), pygame.SRCALPHA)
    image.fill((255, 255, 255, 0))

    # Страните са на еднакво разстояние от оста при всеки наклон.
    pixel_center = (scale - 1) / 2
    start_x = (x1 - left) * scale + pixel_center
    start_y = (y1 - top) * scale + pixel_center
    end_x = (x2 - left) * scale + pixel_center
    end_y = (y2 - top) * scale + pixel_center
    direction = atan2(y2 - y1, x2 - x1)
    half_width = (thickness * scale - 1) / 2
    offset_x = -half_width * sin(direction)
    offset_y = half_width * cos(direction)
    corners = (
        (round(start_x + offset_x), round(start_y + offset_y)),
        (round(end_x + offset_x), round(end_y + offset_y)),
        (round(end_x - offset_x), round(end_y - offset_y)),
        (round(start_x - offset_x), round(start_y - offset_y)),
    )
    pygame.draw.polygon(image, "white", corners)
    _screen.blit(pygame.transform.smoothscale(image, (width, height)), (left, top))


@lru_cache(maxsize=8)
def _circle_image(radius, scale, offset_x, offset_y):
    diameter = 2 * radius + 1
    size = diameter * scale
    image = pygame.Surface((size, size), pygame.SRCALPHA)
    image.fill((255, 255, 255, 0))
    center = (size // 2 + offset_x, size // 2 + offset_y)
    pygame.draw.circle(image, "white", center, radius * scale)
    return pygame.transform.smoothscale(image, (diameter, diameter))


def _run():
    global _screen
    pygame.init()
    try:
        _screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Махало")
        clock = pygame.time.Clock()
        init()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
            _screen.fill("black")
            render()
            pygame.display.flip()
            update()
            clock.tick(60)
    finally:
        pygame.quit()


if __name__ == "__main__":
    _run()
