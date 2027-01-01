# /apynimation/preffects.py
# defines a bunch of basic but slow effects that should be pre-baked
# v0.0.0-indev  /  use current commit as the version

from .color import colorlerp_pow
import pygame as pg


def draw_gradient(target, col_1, col_2, offset=0, res=20, horizontal=False):
    # TODO: gradient of any angle??
    rect = target.get_rect()
    # rect.inflate_ip(-200, -200) # testing

    if horizontal:
        # working around the fucking bug
        pg.draw.rect(target, col_1, (rect.x, rect.y, rect.w/2, rect.h))
        pg.draw.rect(target, col_2, (rect.x + rect.w/2, rect.y, rect.w/2, rect.h))
        # ok let's do the thing
        length = rect.w + abs(offset)
        width = int(length / (res - 1)) + 1
        # also TODO: use polygons instead of lines
        for i in range(1, res-1):
            f = i / (res - 1)
            x = rect.x - max(offset, 0) + length * f
            color = colorlerp_pow(col_1, col_2, f)
            p1 = (x + offset, rect.y)
            p2 = (x, rect.y + rect.h)
            pg.draw.line(target, color, p1, p2, width)
    else:
        # same as above but vertical
        pg.draw.rect(target, col_1, (rect.x, rect.y, rect.w, rect.h/2))
        pg.draw.rect(target, col_2, (rect.x, rect.y + rect.h/2, rect.w, rect.h/2))
        length = rect.h + abs(offset)
        width = int(length / (res - 1)) + 1
        # yet another TODO: refactor???? i don't like this repetition
        for i in range(1, res-1):
            f = i / (res - 1)
            y = rect.y - max(offset, 0) + length * f
            color = colorlerp_pow(col_1, col_2, f)
            p1 = (rect.x, y + offset)
            p2 = (rect.x + rect.w, y)
            pg.draw.line(target, color, p1, p2, width)
