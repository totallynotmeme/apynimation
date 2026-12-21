from apynimation import *
from apynimation.crash_handler import WindowHandler


Window.set_res((1600, 900))
Window.set_fps(60)
Window.create("Crash handler test")

crash_handler = WindowHandler(Window)


sky_color = pg.Color(20, 40, 80)
Window.clear = lambda: Window.surface.fill(sky_color)


scene = Scene()
Window.scene = scene


horizon_color = pg.Color(255, 0, 0)
horizon_x = Window.res[0] - 200
horizon_top = Point(horizon_x, 0)
horizon_bot = Point(horizon_x, Window.res[1])

font = pg.font.SysFont("consolas", 25)
scene.add(
    Line(horizon_top, horizon_bot, color=horizon_color, width=5),
    Rect(horizon_x, 0, 200, Window.res[1], color="black"),
    Text(font, "Move your mouse to the right side of the screen", pos=(25, 25)),
)


while Window.is_open:
    # TODO: make it properly handle errors thrown in event handlers
    # so it doesn't eat 100% of CPU when it keeps crashing in a loop.
    # you can wrap Window.step + Window.draw() for a temporary bypass.
    # if your window ever gets stuck, hit ctrl+c in the console, or just close it

    with crash_handler:
        factor = min(10000 / (horizon_x - Input.mouse_pos.x), 255)
        horizon_color.update(int(factor), 0, 0)

    Window.finish_frame()
