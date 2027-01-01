# WIP demo(?)
# this is currently used for testing new features.
# things might change a lot


from apynimation import *
from apynimation.crash_handler import WindowHandler
from apynimation.preffects import *
#from apynimation.three_d import *
#from apynimation import logic
#from apynimation import ui
from math import sin, cos

Window.set_res((1600, 900))
Window.set_fps(60)
Window.create("Window")

crash_handler = WindowHandler(Window)


# col_1 = Color((0, 20, 40))
# col_2 = Color((200, 50, 200))

# from timeit import timeit
# print(timeit(lambda: powerlerp_col(col_1, col_2, 0.5, prop="hsva"), number=50000))
# print(timeit(lambda: col_1.lerp(col_2, 0.5), number=50000))
# exit()


surface = pg.Surface(Window.res)
Window.add(Sprite(surface))
# Window.add(Rect(100, 100, Window.res[0]-200, Window.res[1]-200, width=1))
Window.add(crash_handler)
font = pg.font.SysFont("consolas", 20)
fps_counter = Window.add(Text(font, pos=(10, 10)))

col_1 = Color((255, 0, 0))
col_2 = Color((0, 0, 255))


that_layer = LayerMasked()
Window.add(that_layer)

that_layer_bg = pg.Surface(Window.res)

draw_gradient(that_layer_bg, col_2, col_1, -100, res=20)
pg.draw.line(that_layer_bg, "red", (Window.center.x, 0), (Window.center.x, Window.res[1]), 50)

@that_layer.function
def clear():
    that_layer.surf.blit(that_layer_bg, (0, 0))


# y0 = 0
# y1 = Window.res[1] / 3
# y2 = y1 * 2
# y3 = Window.res[1]
#
# segments = 10
# seg_minus_1 = segments - 1

while Window.is_open:
    """
    width = int(min(Window.t * 200, Window.res[0]/seg_minus_1 + 1))

    with crash_handler:
        for i in range(segments):
            x = i * Window.res[0] / seg_minus_1
            color_top = col_1.lerp(col_2, i/seg_minus_1)
            color_mid = colorlerp_pow(col_1, col_2, i/seg_minus_1, power=sin(Window.t)/2 + 1.5)
            color_bot = colorlerp_by_prop(col_1, col_2, i/seg_minus_1, prop="hsva")
            pg.draw.line(surface, color_top, (x, y0), (x, y1), width)
            pg.draw.line(surface, color_mid, (x, y1), (x, y2), width)
            pg.draw.line(surface, color_bot, (x, y2), (x, y3), width)
    """

    offset = sin(Window.t) * 800
    mask_pos = Window.center + (sin(Window.t / 1.2) * 300, 0)
    fps_counter.text = f"FPS: {Window.clock.get_fps():.1f}"

    with crash_handler:
        # updating the mask
        that_layer.mask.fill((0, 0, 0, 0))
        pg.draw.circle(that_layer.mask, (255, 255, 255, 255), mask_pos, 300)
        # redrawing the gradient (not recommended to do on each frame)
        surface.fill("black")
        draw_gradient(surface, col_1, col_2, offset, res=50)

    Window.finish_frame()
