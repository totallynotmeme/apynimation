from apynimation import *
from apynimation.crash_handler import WindowHandler


Window.set_res((1600, 900))
Window.set_fps(60)
Window.create("Crash handler test")

crash_handler = WindowHandler(Window)


sky_color = pg.Color(0, 63, 127)
Window.clear = lambda: Window.surface.fill(sky_color)


scene = Scene()
Window.scene = scene

water_y = 600
water_color = pg.Color(0, 50, 100)

circle = Circle(Input.mouse_pos, r=20, width=0)
scene.add(circle)
scene.add(Rect(0, water_y, *Window.res, color=water_color))


@add_to(scene)
class reflected(Drawable):
    def __init__(self):
        self.center = pg.Vector2(0, 0)
        self.w = 50
        self.h = 50
        self.color = pg.Color(30, 100, 150)

    def draw(self, target):
        x = self.center.x - self.w / 2
        y = self.center.y - self.h / 2
        pg.draw.ellipse(target, self.color, (x, y, self.w, self.h))


while Window.is_open:
    # TODO: make it properly handle errors thrown in event handlers
    # so it doesn't eat 100% of CPU when it keeps crashing in a loop.
    # you can wrap Window.step + Window.draw() for a temporary bypass.
    # if your window ever gets stuck, hit ctrl+c in the console, or just close it

    with crash_handler:
        y = water_y - Input.mouse_pos.y
        reflected.center.update(Input.mouse_pos.x, y ** 0.9 + 600)
        reflected.h = int(y ** 0.5)

    Window.finish_frame()
